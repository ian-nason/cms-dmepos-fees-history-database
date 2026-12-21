"""Acceptance tests for the built cms-dmepos-fees-history database.

Run after `build_database.py reconcile` + `finalize`:
    DME_FEES_WORK=/path/to/work .venv/bin/pytest tests/ -q
"""
from pathlib import Path
import hashlib, io, json, os, re, zipfile

import duckdb
import pytest

ROOT = Path(__file__).resolve().parent.parent
WORK = Path(os.environ.get("DME_FEES_WORK", "/home/inason/datapond-scratch/run-20261221-fable/dme-fees"))
DB = WORK / "db" / "cms_dmepos_fees_history.duckdb"


@pytest.fixture(scope="session")
def con():
    c = duckdb.connect(str(DB), read_only=True,
                       config={"threads": "2", "memory_limit": "2GiB"})
    yield c
    c.close()


@pytest.fixture(scope="session")
def recon():
    return json.loads((WORK / "lock-reconciliation.json").read_text())


def test_grid_matches_pinned_lock_exactly(recon):
    g = recon["grid"]
    assert g["lock_tables"] == 294 and g["built_tables"] == 294
    assert g["lock_rows"] == 1408459 and g["built_rows"] == 1408459
    assert g["missing_vs_lock"] == [] and g["extra_vs_lock"] == []
    assert g["mismatched"] == [] and g["member_sha_mismatches"] == []


def test_text_lock_tables_reproduced_and_backlog_finished(recon):
    t = recon["text"]
    assert t["lock_tables"] == 63 and t["lock_rows"] == 7735668
    assert t["missing_vs_lock"] == [] and t["mismatched_vs_lock"] == []
    assert t["built_rows"] >= t["lock_rows"]
    # the recorded 42-file disk backlog is now ingested (as tables or byte-identical aliases)
    backlog = json.loads((ROOT / "locks" / "fee-text-backlog.json").read_text())
    blocked = [(x["edition"], x["member"]) for x in backlog["pending"] if x["reason"] == "disk preflight"]
    covered = {(r["edition"], r["member"]) for r in t["new_tables_from_recorded_backlog"]}
    receipts = [json.loads(p.read_text()) for p in (WORK / "text-receipts").glob("*.json")]
    aliased = {(r["edition"], r["member"]) for r in receipts if r["status"] == "byte_identical_alias"}
    # a blocked file may also have turned out non-tilde once finally read: then it must
    # carry an explicit reviewed disposition in the member census
    con = duckdb.connect(str(DB), read_only=True)
    reviewed = {tuple(r) for r in con.execute(
        "select edition, member from source_members where disposition in "
        "('txt_variant_not_ingested','verified_tsv_grid_alternative','document_or_notes')").fetchall()}
    con.close()
    missing = [b for b in set(blocked) if b not in covered and b not in aliased and b not in reviewed]
    assert missing == [], missing


def test_row_counts_match_metadata(con):
    for name, rows in con.execute(
            "select table_name, row_count from _metadata where table_name not like '\\_%' escape '\\'").fetchall():
        assert con.execute(f'select count(*) from "{name}"').fetchone()[0] == rows, name


def test_fees_long_view_unions_all_long_tables(con):
    tables = [r[0] for r in con.execute(
        "select table_name from _metadata where table_name like 'text\\_%' escape '\\'").fetchall()]
    total = sum(con.execute(f'select count(*) from "{t}"').fetchone()[0] for t in tables)
    assert con.execute("select count(*) from fees_long").fetchone()[0] == total
    # keys present and never null for year/hcpcs
    nulls = con.execute("select count(*) from fees_long where year is null or hcpcs is null").fetchone()[0]
    assert nulls == 0


def test_long_record_byte_roundtrip_spot(con):
    """Rebuild one long-record source file from the database and hash it."""
    receipts = sorted((WORK / "text-receipts").glob("*.json"))
    passed = [json.loads(p.read_text()) for p in receipts]
    passed = [r for r in passed if r["status"] == "passed"][:2]
    assert passed
    for r in passed:
        has_trunc = bool(r.get("truncated_source_records"))
        cols = r["columns"] + (["source_truncated_trailing_fields"] if has_trunc else []) + ["source_line_ending"]
        cur = con.execute("select " + ",".join(f'"{k}"' for k in cols) +
                          f' from "{r["table"]}" order by rowid')
        h = hashlib.sha256()
        while part := cur.fetchmany(8192):
            for row in part:
                if has_trunc:
                    fields, tr, ending = row[:-2], int(row[-2]), row[-1]
                    fields = fields[:len(r["columns"]) - tr] if tr else fields
                else:
                    fields, ending = row[:-1], row[-1]
                h.update(("~".join(fields) + ending).encode(r["encoding"]))
        h.update(r["source_terminal_marker"].encode(r["encoding"]))
        assert h.hexdigest() == r["member_sha256"], r["table"]


def test_truncated_source_records_isolated_to_new_backlog_files():
    """Only files outside the 2026-11-29 validated 63 may carry CMS-truncated records."""
    lock = json.loads((ROOT / "locks" / "fee-text-source-lock.json").read_text())
    locked = {t["table"] for t in lock["source_validation"]["tables"] if t["status"] == "passed"}
    for p in (WORK / "text-receipts").glob("*.json"):
        r = json.loads(p.read_text())
        if r["status"] == "passed" and r.get("truncated_source_records"):
            assert r["table"] not in locked, r["table"]
            for m in r["truncated_source_records"]:
                assert m["truncated_trailing_fields"] > 0 and m["raw"]


def test_grid_source_rows_reconstruct_member(con):
    """A sampled grid member's parsed CSV is reconstructible from _source_rows."""
    tag, member = con.execute(
        "select archive, member from _source_rows group by 1,2 order by 1,2 limit 1").fetchone()
    rows = [json.loads(x[0]) for x in con.execute(
        "select cells_json from _source_rows where archive=? and member=? order by source_row",
        [tag, member]).fetchall()]
    with zipfile.ZipFile(WORK / "sources" / (tag + ".zip")) as z:
        b = z.read(member)
    import csv as _csv
    try:
        s = b.decode("utf-8-sig")
    except UnicodeDecodeError:
        s = b.decode("cp1252")
    assert rows == list(_csv.reader(io.StringIO(s, newline="")))


def test_sources_all_pinned(con):
    n, ok = con.execute(
        "select count(*), sum(case when matches_pinned_2026_11_29_lock then 1 else 0 end) from sources").fetchone()
    assert n == 125 and ok == 125


def test_member_census_complete_and_dispositioned(con):
    rows = con.execute("select count(*) from source_members where disposition is null or disposition=''").fetchone()[0]
    assert rows == 0
    # every selected table's member appears in the census
    census = con.execute("select count(distinct detail) from source_members "
                         "where disposition in ('grid_table','long_record_table')").fetchone()[0]
    tables = con.execute("select count(*) from _metadata where table_name like 'fees\\_%' escape '\\' "
                         "or table_name like 'text\\_%' escape '\\'").fetchone()[0]
    assert census == tables, (census, tables)


def test_aliases_never_double_counted(con):
    alias_tables = {r[0] for r in con.execute("select distinct canonical_table from member_aliases").fetchall()}
    meta = {r[0] for r in con.execute("select table_name from _metadata").fetchall()}
    assert alias_tables <= meta           # canonical targets exist
    # grid dedupe is per named edition (cross-edition duplicates are deliberately
    # separate tables, exactly as in the 2026-11-29 lock): within one edition a
    # byte-identical member must never become two tables
    dup_grid = con.execute("""
        select edition, member_sha256 from source_members
        where disposition = 'grid_table' and member_sha256 <> ''
        group by 1, 2 having count(distinct detail) > 1""").fetchall()
    assert dup_grid == []
    # long-record dedupe is global: one table per byte-identity anywhere
    dup_text = con.execute("""
        select member_sha256 from source_members
        where disposition = 'long_record_table' and member_sha256 <> ''
        group by 1 having count(distinct detail) > 1""").fetchall()
    assert dup_text == []
    # every alias ledger row points at a live table, never at another alias
    assert con.execute("select count(*) from member_aliases a where a.canonical_table in "
                       "(select member from member_aliases)").fetchone()[0] == 0


def test_no_2026_grid_and_no_2027_anything(con):
    g = con.execute("select count(*) from _metadata where table_name like 'fees\\_dme26%' escape '\\'").fetchone()[0]
    assert g == 0
    assert con.execute("select count(*) from sources where edition like 'DME27%'").fetchone()[0] == 0


def test_txt_review_finished(con):
    pend = con.execute("select count(*) from source_members where lower(member) like '%.txt' "
                       "and (disposition is null or disposition='pending')").fetchone()[0]
    assert pend == 0
