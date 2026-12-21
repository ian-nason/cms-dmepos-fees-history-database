"""cms-dmepos-fees-history: bounded historical DMEPOS fee-schedule product.

Rebuilds, from the pinned 2026-11-29 source inventory (107 CMS edition pages /
125 downloads; 121 pre-2026 archives), the two staged-and-destroyed fee
components as ONE DuckDB database, and finishes the recorded backlog:

  * grid component  - the 294 selected CSV/tab/workbook grid product tables
    (editions 1998-2025), ported verbatim from the preserved build_fee_history.py
    (registry evidence 2026-11-29/cms-fee-staging). 2026 grid products are NOT
    rebuilt here: they live in the separate live cms-dmepos-fees-2026 product.
  * long-record component - every supported tilde-delimited DMEPOS/PEN
    long-record TXT file in all 125 downloads (the 63 previously validated
    files, the 42 that stopped at the old disk preflight, and byte-identical
    aliases recorded, never double-counted), ported verbatim from the preserved
    build_fee_text.py.
  * member census + TXT format review - one row per archive member with an
    explicit disposition, finishing the recorded "202 TXT entries require
    format/distinctness review".

Original CMS lexical values, suppression, blank cells and every source record
are retained; no payment calculations occur. All downloads are plain requests.
Every archive byte-hash is verified against the pinned source locks; drift
fails loudly.

Stages (run in order; each is resumable through receipts):
  download  grid  text  review  finalize
"""
from pathlib import Path
import argparse, csv, datetime, hashlib, io, json, os, re, shutil, sys, time, zipfile, zlib

import duckdb, requests

sys.path.insert(0, str(Path(__file__).resolve().parent))
from fee_insert import insert_rows
from fee_xlsx import grid, biff_grid, WORKBOOK_ALIASES, validate_alias

ROOT = Path(__file__).resolve().parent
LOCKS = ROOT / "locks"
RESERVE = 5 * 1024**3
DB_NAME = "cms_dmepos_fees_history.duckdb"
INDEX_URL = "https://www.cms.gov/medicare/payment/fee-schedules/dmepos/dmepos-fee-schedule"
TEXT_BATCH = 32768  # deviation from the preserved script's 4096: same strict path, fewer round trips

schema16 = ["year","hcpcs","modifier","second_modifier","jurisdiction","category","status","region","state",
            "original_base_year_fee","ceiling","floor","updated_fee_schedule_amount","gap_fill_indicator",
            "pricing_change_indicator","short_description"]
schema17 = schema16[:-1] + ["rural_indicator","short_description"]
schema9  = ["year","hcpcs","modifier","second_modifier","original_base_year_fee","state",
            "updated_fee_schedule_amount","rural_indicator","short_description"]


def q(x): return '"' + x.replace('"', '""') + '"'

def sha(p: Path) -> str:
    with p.open("rb") as f:
        return hashlib.file_digest(f, "sha256").hexdigest()

def dump(p: Path, v): p.write_text(json.dumps(v, indent=2) + "\n")

def utcnow(): return datetime.datetime.now(datetime.timezone.utc).isoformat()


def load_inventory():
    """The pinned official inventory: list of (edition dict), 107 pages / 125 downloads."""
    return json.loads((LOCKS / "fee-inventory-complete.json").read_text())


def expected_archives():
    """tag -> {url, edition, landing_page, sha256, bytes} for all 125 downloads."""
    inv = load_inventory()
    hist = json.loads((LOCKS / "fees-history-source-lock.json").read_text())["files"]
    f2026 = json.loads((LOCKS / "fees-2026-archives.json").read_text())["files"]
    by_tag = {Path(f["path"]).stem: f for f in hist + f2026}
    out = {}
    for e in inv:
        for dl in e["downloads"]:
            tag = hashlib.sha256(dl["url"].encode()).hexdigest()[:12]
            lock = by_tag.get(tag)
            assert lock is not None, f"download {dl['url']} has no pinned hash in the locks"
            out[tag] = dict(url=dl["url"], edition=e["title"], landing_page=e["url"],
                            sha256=lock["sha256"], bytes=lock["bytes"])
    assert len(out) == 125, f"expected 125 pinned downloads, got {len(out)}"
    return out


def connect(work: Path):
    dbdir = work / "db"; dbdir.mkdir(parents=True, exist_ok=True)
    spill = dbdir / "spill"; spill.mkdir(exist_ok=True)
    c = duckdb.connect(str(dbdir / DB_NAME), config={
        "threads": "2", "memory_limit": "2GiB",
        "max_temp_directory_size": "2GiB", "temp_directory": str(spill)})
    return c


# ---------------------------------------------------------------- download
def stage_download(work: Path):
    exp = expected_archives()
    srcdir = work / "sources"; srcdir.mkdir(parents=True, exist_ok=True)
    receipts = []
    for tag, meta in exp.items():
        p = srcdir / (tag + ".zip"); rp = srcdir / (tag + ".receipt.json")
        if rp.exists() and p.exists():
            r = json.loads(rp.read_text())
            if r.get("sha256") == meta["sha256"]:
                receipts.append(r); continue
        assert shutil.disk_usage(srcdir).free > RESERVE + 256 * 1024**2, "disk reserve"
        started = utcnow()
        with requests.get(meta["url"], stream=True, timeout=(20, 120)) as resp:
            resp.raise_for_status()
            tmp = srcdir / (tag + ".part")
            with tmp.open("wb") as out:
                total = 0
                for block in resp.iter_content(1048576):
                    total += len(block); assert total < 64 * 1024**2
                    out.write(block)
            os.replace(tmp, p)
        got = sha(p)
        r = dict(tag=tag, url=meta["url"], edition=meta["edition"], landing_page=meta["landing_page"],
                 retrieved_utc=started, finished_utc=utcnow(), http_status=resp.status_code,
                 bytes=p.stat().st_size, sha256=got,
                 expected_sha256=meta["sha256"], expected_bytes=meta["bytes"],
                 matches_pinned_lock=(got == meta["sha256"] and p.stat().st_size == meta["bytes"]))
        dump(rp, r); receipts.append(r)
        if not r["matches_pinned_lock"]:
            raise AssertionError(f"SOURCE DRIFT: {meta['url']} now serves sha256 {got} "
                                 f"(pinned {meta['sha256']}). Stop and report.")
        print("FETCHED", meta["edition"], tag, p.stat().st_size, flush=True)
    bad = [r for r in receipts if not r["matches_pinned_lock"]]
    assert not bad, bad
    dump(work / "download-summary.json", dict(
        archives=len(receipts), total_bytes=sum(r["bytes"] for r in receipts),
        all_match_pinned_locks=True, finished_utc=utcnow()))
    print("DOWNLOAD COMPLETE", len(receipts), "archives", flush=True)


# ---------------------------------------------------------------- grid (port of build_fee_history.py)
def stage_grid(work: Path):
    import libarchive
    inventory = load_inventory()
    exp = expected_archives()
    srcdir = work / "sources"
    receipts_dir = work / "grid-receipts"; receipts_dir.mkdir(exist_ok=True)
    c = connect(work)
    c.execute("create table if not exists _metadata(table_name varchar primary key,row_count bigint,description varchar,source_url varchar,built_at timestamp)")
    c.execute("create table if not exists _columns(table_name varchar,column_name varchar,data_type varchar,description varchar)")
    c.execute("create table if not exists _source_rows(archive varchar,member varchar,source_row integer,classification varchar,cells_json varchar)")
    seen = set(); results = []; aliases = {}

    def payload(path, name, info):
        try:
            with zipfile.ZipFile(path) as z: b = z.read(name)
        except NotImplementedError:
            with libarchive.file_reader(str(path)) as ar:
                b = next(b"".join(e.get_blocks()) for e in ar if e.pathname == name)
        assert len(b) == info.file_size and zlib.crc32(b) == info.CRC, (name, "CRC/size mismatch")
        return b

    for edition in inventory:
        if edition["title"].startswith("DME26-"): continue   # live cms-dmepos-fees-2026 covers these
        for dl in edition["downloads"]:
            url = dl["url"]
            if url in seen: continue
            seen.add(url); tag = hashlib.sha256(url.encode()).hexdigest()[:12]
            receipt = receipts_dir / (tag + ".json")
            if receipt.exists():
                r = json.loads(receipt.read_text())
                if r["status"] != "blocked":
                    results.append(r)
                    for t in r["tables"]: aliases[(r["edition"], t["member_sha256"])] = t["table"]
                    continue
            p = srcdir / (tag + ".zip")
            record = dict(edition=edition["title"], landing_page=edition["url"], url=url, tables=[],
                          excluded_members=[], aliases=[], status="pending",
                          free_before=shutil.disk_usage(work).free)
            try:
                assert shutil.disk_usage(work).free > RESERVE + 256 * 1024**2, "5 GiB reserve plus working allowance required"
                assert p.exists(), f"archive {tag} missing; run download first"
                record.update(archive_bytes=p.stat().st_size, sha256=sha(p), archive_path=str(p),
                              retrieved_utc=json.loads((srcdir / (tag + ".receipt.json")).read_text())["retrieved_utc"])
                assert record["sha256"] == exp[tag]["sha256"], (tag, "archive hash does not match the pinned lock")
                with zipfile.ZipFile(p) as z: infos = z.infolist()
                for index, info in enumerate(infos):
                    n = info.filename
                    matrix_txt = n.lower() == "l code pricing update.txt"
                    workbook_only = tag in {"c11d9b5d93d5", "f57131d0a2fb", "4c71a1484f2a", "7bf163b42869"} and n.lower().endswith(".xlsx")
                    misnamed_csv = tag == "fed89903f9a7" and n == "d07_jan.xls"
                    if tag == "fed89903f9a7" and n == "d07_jan.csv":
                        record["excluded_members"].append(dict(name=n, reason="BIFF workbook mislabeled CSV by CMS. The actual text CSV is d07_jan.xls, selected separately. Original binary retained.")); continue
                    if not n.lower().endswith(".csv") and not matrix_txt and not workbook_only and not misnamed_csv:
                        record["excluded_members"].append(dict(name=n, reason="Original archive retained; alternative-format or document not ingested by this CSV release. Distinctness remains to be assessed where no CSV equivalent is validated.")); continue
                    started = time.monotonic(); b = payload(p, n, info); h = hashlib.sha256(b).hexdigest()
                    if workbook_only:
                        target_tag, target_member = WORKBOOK_ALIASES[tag]
                        target_record = json.loads((receipts_dir / (target_tag + ".json")).read_text())
                        target_table = next(t for t in target_record["tables"] if t["member"] == target_member)
                        with zipfile.ZipFile(srcdir / (target_tag + ".zip")) as target_zip:
                            proof = validate_alias(b, target_zip.read(target_member))
                        record["aliases"].append(dict(member=n, member_sha256=h, table=target_table["table"], reason="Verified workbook format representation of selected CSV", validation=proof)); continue
                    if (edition["title"], h) in aliases:
                        record["aliases"].append(dict(member=n, member_sha256=h, table=aliases[(edition["title"], h)], reason="Byte-identical CSV in the same named source edition")); continue
                    if b.startswith(bytes.fromhex("d0cf11e0a1b11ae1")):
                        rows, sheet = biff_grid(b); encoding = "BIFF workbook mislabeled CSV; underlying numeric values represented with round-trip Python float text; original binary retained"
                    elif workbook_only:
                        rows, sheet = grid(b); encoding = "XLSX XML literals; shared strings resolved; numeric XML text preserved; independently checked with openpyxl"
                    else:
                        try: s = b.decode("utf-8-sig"); encoding = "utf-8-sig"
                        except UnicodeDecodeError: s = b.decode("cp1252"); encoding = "cp1252"
                        rows = list(csv.reader(io.StringIO(s, newline=""), delimiter="\t" if matrix_txt else ","))
                    hi = next((i for i, r in enumerate(rows) if "HCPCS" in [v.strip().upper() for v in r] or (r and r[0].strip().upper() in ("STATE", "CBA STATE") and any("ZIP" in k.upper() for k in r)) or (len(r) > 3 and r[1:3] == ["JURIS", "CATG"] and all(re.fullmatch(r"[A-Z][0-9]{4}", x.strip()) for x in r[3:]))), None)
                    if hi is None:
                        record["excluded_members"].append(dict(name=n, reason="No supported header; pending parser review", member_sha256=h)); continue
                    header = rows[hi]; upper = [v.strip().upper() for v in header]
                    hcpcs = upper.index("HCPCS") if "HCPCS" in upper else None; cols = []
                    for j, k in enumerate(header):
                        name = k.strip() or "blank_column_" + str(j + 1)
                        if name.lower() in [a.lower() for a in cols]: name += "__" + str(j + 1)
                        cols.append(name)
                    data = []; audit = []
                    for i, r in enumerate(rows):
                        isdata = i > hi and len(r) > (hcpcs or 0) and bool(re.fullmatch(r"[A-Z][0-9]{4}|[0-9]{5}", r[hcpcs].strip()) if hcpcs is not None else re.fullmatch("[A-Z]{2}", r[0].strip()))
                        kind = "data" if isdata else "header" if i == hi else "blank" if not any(v.strip() for v in r) else "preamble_or_note"
                        audit.append([tag, n, str(i + 1), kind, json.dumps(r, ensure_ascii=False)])
                        if isdata:
                            assert len(r) <= len(cols) or not any(r[len(cols):]), (n, i, "unexpected populated excess columns")
                            data.append(tuple((r + [""] * len(cols))[:len(cols)] + [edition["title"], n, str(i + 1)]))
                    if not data:
                        record["excluded_members"].append(dict(name=n, reason="Recognized layout with zero valid HCPCS or state records; template/document, not fee data", member_sha256=h)); continue
                    table = "fees_" + re.sub("[^a-z0-9]+", "_", edition["title"].lower()).strip("_") + "_" + tag + "_" + str(index + 1)
                    c.execute("begin")
                    try:
                        exists = c.execute("select count(*) from _metadata where table_name=?", [table]).fetchone()[0]
                        if not exists:
                            c.execute("create table " + q(table) + " (" + ",".join(q(k) + " varchar" for k in cols + ["source_edition", "source_member", "source_row"]) + ")")
                            insert_rows(c, table, cols + ["source_edition", "source_member", "source_row"], data)
                            insert_rows(c, "_source_rows", ["archive", "member", "source_row", "classification", "cells_json"], audit)
                            c.execute("insert into _metadata values(?,?,?,?,current_timestamp)", [table, len(data), edition["title"] + " / " + n, url])
                            c.execute("insert into _columns select r[1],r[2],r[3],r[4] from unnest(?::varchar[][]) t(r)", [[[table, k, "VARCHAR", "Original CMS column: " + orig] for k, orig in zip(cols, header)]])
                        assert c.execute("select * from " + q(table) + " order by rowid").fetchall() == data
                        restored = c.execute("select cells_json from _source_rows where archive=? and member=? order by source_row", [tag, n]).fetchall()
                        assert [json.loads(x[0]) for x in restored] == rows
                        c.execute("commit"); c.execute("checkpoint")
                    except Exception:
                        c.execute("rollback"); raise
                    aliases[(edition["title"], h)] = table
                    print("MEMBER", edition["title"], n, len(data), "seconds", round(time.monotonic() - started, 2), flush=True)
                    record["tables"].append(dict(table=table, member=n, encoding=encoding, rows=len(data), source_rows=len(rows), header_row=hi + 1, original_header=header, columns=cols, member_sha256=h, crc32=info.CRC, all_source_rows_preserved=True, all_cells_equal=True))
                record["status"] = "csv_products_validated" if record["tables"] or record["aliases"] else "retained_needs_other_format_parser"
            except Exception as e:
                record["status"] = "blocked"; record["error"] = str(e)
            record["free_after"] = shutil.disk_usage(work).free
            dump(receipt, record); results.append(record)
            print(record["edition"], record["status"], len(record["tables"]), flush=True)
    c.close()
    blocked = [r for r in results if r["status"] == "blocked"]
    dump(work / "grid-checkpoint.json", dict(
        status="complete" if not blocked else "blocked",
        archives=len(results), tables=sum(len(r["tables"]) for r in results),
        rows=sum(t["rows"] for r in results for t in r["tables"]),
        aliases=sum(len(r["aliases"]) for r in results),
        blocked=[dict(edition=r["edition"], error=r.get("error")) for r in blocked],
        finished_utc=utcnow()))
    assert not blocked, blocked
    print("GRID COMPLETE", flush=True)


# ---------------------------------------------------------------- text (port of build_fee_text.py)
def edition_sort(a):
    title = a["edition"]; full = re.search(r"(?:19|20)\d{2}", title)
    if full: year = int(full.group())
    else:
        short = re.match(r"d(?:me)?[-_ ]?(\d{2})", title, re.I)
        y = int(short[1]) if short else -1
        year = (1900 + y if y >= 90 else 2000 + y) if y >= 0 else -1
    return year, title.casefold()


def stage_text(work: Path):
    import libarchive
    exp = expected_archives()
    srcdir = work / "sources"
    receipts_dir = work / "text-receipts"; receipts_dir.mkdir(exist_ok=True)
    sources = sorted(({"edition": m["edition"], "url": m["url"], "sha256": m["sha256"], "tag": t}
                      for t, m in exp.items()), key=edition_sort, reverse=True)

    def payload(p, info):
        try:
            with zipfile.ZipFile(p) as z: b = z.read(info)
        except NotImplementedError:
            with libarchive.file_reader(str(p)) as ar:
                b = next(b"".join(e.get_blocks()) for e in ar if e.pathname == info.filename)
        assert len(b) == info.file_size and zlib.crc32(b) == info.CRC
        return b

    c = connect(work)
    c.execute("create table if not exists _metadata(table_name varchar primary key,row_count bigint,description varchar,source_url varchar,built_at timestamp)")
    c.execute("create table if not exists _columns(table_name varchar,column_name varchar,data_type varchar,description varchar)")
    seen = {}; results = []; pending = []
    for a in sources:
        tag = a["tag"]; p = srcdir / (tag + ".zip")
        assert sha(p) == a["sha256"], (tag, "archive hash drifted from the pinned lock")
        with zipfile.ZipFile(p) as z: infos = z.infolist()
        for info in infos:
            n = info.filename
            if not n.lower().endswith(".txt"): continue
            key = tag + "-" + hashlib.sha256(n.encode()).hexdigest()[:10]
            receipt = receipts_dir / (key + ".json")
            if receipt.exists():
                r = json.loads(receipt.read_text()); results.append(r)
                if r.get("table"): seen[r["member_sha256"]] = r["table"]
                continue
            free = shutil.disk_usage(work).free; required = RESERVE + 3 * info.file_size + 600 * 1024**2
            if free < required:
                pending.append(dict(edition=a["edition"], url=a["url"], member=n, reason="disk preflight", free_bytes=free, required_bytes=required)); continue
            try:
                b = payload(p, info)
                if not re.match(rb"\d{4}~[A-Z]\d{4}~", b):
                    pending.append(dict(edition=a["edition"], url=a["url"], member=n, reason="Not a supported tilde long-record layout; many TSV files duplicate selected grid products, fixed-width variants need separate review")); continue
                try: s = b.decode("utf-8"); encoding = "utf-8"
                except UnicodeDecodeError: s = b.decode("cp1252"); encoding = "cp1252"
                marker = "\x1a" if s.endswith("\x1a") else ""; content = s[:-1] if marker else s
                first = content.splitlines()[0]; width = len(first.split("~"))
                assert width in (9, 16, 17), (n, width)
                cols = {9: schema9, 16: schema16, 17: schema17}[width]
                mh = hashlib.sha256(b).hexdigest()
                # Pre-scan: CMS occasionally published a record truncated mid-field
                # (e.g. D08_Jan_C d08_jan.txt line 129201). Such records are kept
                # verbatim as a prefix, flagged in an extra per-table column; a file
                # with no such record keeps the original schema exactly.
                truncated_lines = sum(
                    1 for l in content.splitlines()
                    if l and len(l.split("~", width - 1)) != width)
                has_trunc = truncated_lines > 0
                if mh in seen:
                    r = dict(status="byte_identical_alias", edition=a["edition"], url=a["url"], archive_path=str(p), archive_sha256=a["sha256"], member=n, member_sha256=mh, alias_table=seen[mh])
                    dump(receipt, r); results.append(r); continue
                table = "text_" + key.replace("-", "_"); c.execute("begin")
                tech = ["source_edition", "source_member", "source_row", "source_line_ending"] + (
                    ["source_truncated_trailing_fields"] if has_trunc else [])
                malformed = []
                try:
                    c.execute("create table " + q(table) + " (" + ",".join(q(k) + " varchar" for k in cols + tech) + ")")
                    total = 0; batch = []; years = set()
                    def insert(batch):
                        assert shutil.disk_usage(work).free > RESERVE
                        insert_rows(c, table, cols + tech, batch)
                    for line in io.StringIO(content, newline=""):
                        ending = "\r\n" if line.endswith("\r\n") else "\n" if line.endswith("\n") else "\r" if line.endswith("\r") else ""
                        body = line[:-len(ending)] if ending else line; values = body.split("~", width - 1)
                        trunc = 0
                        if len(values) != width:
                            # tolerate ONLY a record truncated mid-record by CMS: a strict
                            # prefix with valid year and HCPCS; anything else still fails.
                            assert 2 <= len(values) < width and re.fullmatch(r"\d{4}", values[0]) and re.fullmatch(r"[A-Z]\d{4}", values[1]), (n, total, "Unexpected source record")
                            trunc = width - len(values)
                            malformed.append(dict(source_row=total + 1, truncated_trailing_fields=trunc, raw=body))
                            values = values + [""] * trunc
                        assert re.fullmatch(r"\d{4}", values[0]) and re.fullmatch(r"[A-Z]\d{4}", values[1]), (n, total, "Unexpected source record")
                        years.add(values[0]); total += 1
                        batch.append(values + [a["edition"], n, str(total), ending] + ([str(trunc)] if has_trunc else []))
                        if len(batch) == TEXT_BATCH: insert(batch); batch = []
                    if batch: insert(batch)
                    assert total > 0 and len(malformed) == truncated_lines
                    # Independent round-trip verifies all parsed fields and exact original bytes.
                    sel = cols + (["source_truncated_trailing_fields"] if has_trunc else []) + ["source_line_ending"]
                    cur = c.execute("select " + ",".join(q(k) for k in sel) + " from " + q(table) + " order by rowid")
                    h = hashlib.sha256(); count = 0
                    while part := cur.fetchmany(4096):
                        for row in part:
                            if has_trunc:
                                fields, tr, ending2 = row[:-2], int(row[-2]), row[-1]
                                fields = fields[:len(cols) - tr] if tr else fields
                            else:
                                fields, ending2 = row[:-1], row[-1]
                            h.update(("~".join(fields) + ending2).encode(encoding)); count += 1
                    h.update(marker.encode(encoding)); assert count == total and h.hexdigest() == mh
                    c.execute("insert into _metadata values(?,?,?,?,current_timestamp)", [table, total, a["edition"] + " / " + n, a["url"]])
                    data = [[table, k, "VARCHAR", "Original CMS long-record field; padding preserved"] for k in cols]
                    c.execute("insert into _columns select r[1],r[2],r[3],r[4] from unnest(?::varchar[][]) t(r)", [data])
                    c.execute("commit"); c.execute("checkpoint")
                except Exception:
                    c.execute("rollback"); raise
                r = dict(status="passed", table=table, rows=total, columns=cols, edition=a["edition"], source_years=sorted(years), url=a["url"], archive_path=str(p), archive_sha256=a["sha256"], member=n, member_bytes=len(b), member_sha256=mh, encoding=encoding, source_terminal_marker=marker, all_cells_and_source_bytes_roundtrip=True, truncated_source_records=malformed, free_before=free, required_preflight=required, free_after=shutil.disk_usage(work).free)
                dump(receipt, r); results.append(r); seen[mh] = table
                print("TEXT PASS", a["edition"], n, total, flush=True)
            except Exception as e:
                pending.append(dict(edition=a["edition"], url=a["url"], member=n, reason=str(e)))
                print("TEXT PENDING", a["edition"], n, str(e), flush=True)
    c.close()
    dump(work / "text-checkpoint.json", dict(
        status="complete", tables=sum(1 for r in results if r["status"] == "passed"),
        rows=sum(r.get("rows", 0) for r in results if r["status"] == "passed"),
        aliases=sum(1 for r in results if r["status"] == "byte_identical_alias"),
        pending=pending, finished_utc=utcnow(),
        free_bytes=shutil.disk_usage(work).free))
    expected_reason = ("Not a supported tilde long-record layout; many TSV files duplicate selected grid "
                       "products, fixed-width variants need separate review")
    hard = [x for x in pending if x["reason"] != expected_reason]
    assert not hard, ("text stage left hard pendings (disk preflight / parse failures)", hard)
    print("TEXT COMPLETE", flush=True)


# ---------------------------------------------------------------- review (member census + TXT format review)
def classify_txt(b: bytes):
    """Bounded structural classification of a non-tilde TXT member."""
    try:
        s = b.decode("utf-8-sig")
    except UnicodeDecodeError:
        try: s = b.decode("cp1252")
        except UnicodeDecodeError: return "binary_undecodable", None
    lines = s.splitlines()
    sample = [l for l in lines[:200] if l.strip()]
    if not sample: return "empty_or_whitespace", None
    tabbed = sum(1 for l in sample if "\t" in l)
    if tabbed >= max(2, len(sample) // 2):
        return "tab_delimited", s
    # fixed-width data: most lines same length and start with HCPCS-like or digits
    lens = {len(l) for l in sample}
    datalike = sum(1 for l in sample if re.match(r"^([A-Z]\d{4}|\d{4,5})\b", l.strip()))
    if len(lens) <= 3 and datalike >= len(sample) // 2:
        return "fixed_width_records", s
    if datalike >= len(sample) // 2:
        return "other_structured_records", s
    return "document_or_notes", s


def read_deflate64(path: Path, info) -> bytes:
    """Deflate64 (method 9) member: raw local-entry bytes + pure inflate64, CRC-checked."""
    import struct, inflate64
    with open(path, "rb") as f:
        f.seek(info.header_offset)
        hdr = f.read(30)
        assert hdr[:4] == b"PK\x03\x04", (info.filename, "bad local header")
        n_len, e_len = struct.unpack("<HH", hdr[26:30])
        f.seek(info.header_offset + 30 + n_len + e_len)
        comp = f.read(info.compress_size)
    b = inflate64.Inflater().inflate(comp)
    assert len(b) == info.file_size and zlib.crc32(b) == info.CRC, (info.filename, "CRC/size mismatch")
    return b


def stage_review(work: Path):
    import libarchive
    exp = expected_archives()
    srcdir = work / "sources"
    grid_receipts = {p.stem: json.loads(p.read_text()) for p in (work / "grid-receipts").glob("*.json")}
    text_receipts = [json.loads(p.read_text()) for p in (work / "text-receipts").glob("*.json")]
    text_by_member = {}
    for r in text_receipts:
        text_by_member[(hashlib.sha256(r["url"].encode()).hexdigest()[:12], r["member"])] = r

    def payload(p, info):
        if info.compress_type == 9:          # Deflate64: libarchive and zipfile both refuse
            return read_deflate64(p, info)
        try:
            with zipfile.ZipFile(p) as z: b = z.read(info)
        except NotImplementedError:
            with libarchive.file_reader(str(p)) as ar:
                b = next(b"".join(e.get_blocks()) for e in ar if e.pathname == info.filename)
        assert len(b) == info.file_size and zlib.crc32(b) == info.CRC
        return b

    c = connect(work)
    rows_out = []
    member_sha_to_table = {}      # for byte-identity accounting across the census
    for tag, meta in exp.items():
        gr = grid_receipts.get(tag)
        if gr:
            for t in gr["tables"]: member_sha_to_table[t["member_sha256"]] = t["table"]
    for r in text_receipts:
        if r["status"] == "passed": member_sha_to_table[r["member_sha256"]] = r["table"]

    grid_table_cache = {}
    def grid_tables_for_edition(edition):
        if edition not in grid_table_cache:
            out = []
            for tag, gr in grid_receipts.items():
                if gr["edition"] == edition:
                    for t in gr["tables"]: out.append(t)
            grid_table_cache[edition] = out
        return grid_table_cache[edition]

    for tag, meta in exp.items():
        p = srcdir / (tag + ".zip")
        gr = grid_receipts.get(tag)
        grid_members = {t["member"]: t for t in gr["tables"]} if gr else {}
        grid_aliases = {a["member"]: a for a in gr["aliases"]} if gr else {}
        grid_excluded = {e["name"]: e for e in gr["excluded_members"]} if gr else {}
        with zipfile.ZipFile(p) as z: infos = z.infolist()
        for info in infos:
            n = info.filename
            txtr = text_by_member.get((tag, n))
            disposition = None; detail = None; msha = None; classification = None
            if n in grid_members:
                t = grid_members[n]; msha = t["member_sha256"]
                disposition, detail = "grid_table", t["table"]
            elif n in grid_aliases:
                a = grid_aliases[n]; msha = a["member_sha256"]
                disposition = "workbook_format_alias" if "workbook" in a["reason"].lower() else "byte_identical_grid_alias"
                detail = a["table"]
            if txtr is not None:
                msha = txtr["member_sha256"]
                if txtr["status"] == "passed":
                    disposition, detail = "long_record_table", txtr["table"]
                else:
                    disposition, detail = "byte_identical_long_record_alias", txtr["alias_table"]
            if disposition is None:
                b = payload(p, info); msha = hashlib.sha256(b).hexdigest()
                if msha in member_sha_to_table:
                    disposition = "byte_identical_to_selected_member"
                    detail = member_sha_to_table[msha]
                elif meta["edition"].startswith("DME26-") and not n.lower().endswith(".txt"):
                    disposition = "covered_by_cms_dmepos_fees_2026"
                    detail = "2026 grid/workbook products are published in the live cms-dmepos-fees-2026 dataset"
                elif n in grid_excluded and not n.lower().endswith(".txt"):
                    disposition = "retained_alternative_format_or_document"
                    detail = grid_excluded[n]["reason"]
                elif n.lower().endswith(".txt"):
                    classification, s = classify_txt(b)
                    if classification == "tab_delimited":
                        # does it duplicate a selected same-edition grid product cell-for-cell?
                        rows = list(csv.reader(io.StringIO(s, newline=""), delimiter="\t"))
                        hi = next((i for i, r in enumerate(rows) if "HCPCS" in [v.strip().upper() for v in r]), None)
                        matched = None
                        if hi is not None:
                            header = [v.strip() for v in rows[hi]]
                            upper = [v.upper() for v in header]
                            hcpcs = upper.index("HCPCS")
                            data = []
                            for i, r in enumerate(rows):
                                if i > hi and len(r) > hcpcs and re.fullmatch(r"[A-Z][0-9]{4}|[0-9]{5}", r[hcpcs].strip()):
                                    data.append(tuple(v for v in r))
                            for t in grid_tables_for_edition(meta["edition"]):
                                if [h.strip() for h in t["original_header"]] != header or t["rows"] != len(data):
                                    continue
                                if not all(len(d) <= len(t["columns"]) or not any(v.strip() for v in d[len(t["columns"]):]) for d in data):
                                    continue  # populated excess columns: never truncate into a false match
                                got = c.execute(
                                    "select " + ",".join(q(k) for k in t["columns"]) + " from " + q(t["table"]) + " order by rowid").fetchall()
                                want = [tuple((list(d) + [""] * len(t["columns"]))[:len(t["columns"])]) for d in data]
                                if sorted(got) == sorted(want):
                                    matched = t["table"]; break
                        if matched:
                            disposition = "verified_tsv_grid_alternative"
                            detail = matched
                        else:
                            disposition = "txt_variant_not_ingested"
                            detail = "tab-delimited but no exact cell-for-cell match to a selected same-edition grid table"
                    elif classification == "fixed_width_records":
                        disposition = "txt_variant_not_ingested"
                        detail = "fixed-width record layout; no pinned CMS record layout validated for this release; original archive retained"
                    elif classification == "document_or_notes":
                        disposition = "document_or_notes"
                        detail = "prose/readme content, not fee data"
                    else:
                        disposition = "txt_variant_not_ingested"
                        detail = "structure: " + classification
                else:
                    disposition = "retained_alternative_format_or_document"
                    detail = "not selected by the grid or long-record parsers"
            rows_out.append((meta["edition"], tag, n, str(info.file_size), msha or "",
                             disposition, classification or "", str(detail)))
            print("REVIEW", meta["edition"], n, disposition, flush=True)
    c.execute("drop table if exists source_members")
    c.execute("""create table source_members(
        edition varchar, archive_tag varchar, member varchar, member_bytes varchar,
        member_sha256 varchar, disposition varchar, txt_classification varchar, detail varchar)""")
    insert_rows(c, "source_members",
                ["edition", "archive_tag", "member", "member_bytes", "member_sha256",
                 "disposition", "txt_classification", "detail"], [list(r) for r in rows_out])
    c.execute("checkpoint"); c.close()
    from collections import Counter
    counts = Counter(r[5] for r in rows_out)
    dump(work / "review-checkpoint.json", dict(members=len(rows_out), dispositions=dict(counts), finished_utc=utcnow()))
    print("REVIEW COMPLETE", dict(counts), flush=True)


# ---------------------------------------------------------------- finalize
def stage_finalize(work: Path):
    from datapond_build import ensure_metadata, build_columns_table, export_dictionary
    exp = expected_archives()
    srcdir = work / "sources"
    grid_receipts = {p.stem: json.loads(p.read_text()) for p in (work / "grid-receipts").glob("*.json")}
    text_receipts = [json.loads(p.read_text()) for p in (work / "text-receipts").glob("*.json")]
    c = connect(work)

    # --- sources table (one row per pinned download; alias ledger separate)
    c.execute("drop table if exists sources")
    c.execute("""create table sources(edition varchar, landing_page varchar, url varchar, archive_tag varchar,
                 archive_bytes bigint, archive_sha256 varchar, retrieved_utc varchar,
                 matches_pinned_2026_11_29_lock boolean, components varchar)""")
    for tag, meta in exp.items():
        r = json.loads((srcdir / (tag + ".receipt.json")).read_text())
        comp = []
        gr = grid_receipts.get(tag)
        if gr and (gr["tables"] or gr["aliases"]): comp.append("grid")
        if any(t.get("archive_sha256") == meta["sha256"] and t["status"] in ("passed", "byte_identical_alias")
               for t in text_receipts): comp.append("long_record")
        if meta["edition"].startswith("DME26-"): comp.append("see cms-dmepos-fees-2026 for 2026 grid products")
        c.execute("insert into sources values(?,?,?,?,?,?,?,?,?)",
                  [meta["edition"], meta["landing_page"], meta["url"], tag, r["bytes"], r["sha256"],
                   r["retrieved_utc"], bool(r["matches_pinned_lock"]), "; ".join(comp) or "retained only"])

    # --- member alias ledger
    c.execute("drop table if exists member_aliases")
    c.execute("""create table member_aliases(kind varchar, edition varchar, member varchar,
                 member_sha256 varchar, canonical_table varchar, reason varchar)""")
    for tag, gr in grid_receipts.items():
        for a in gr["aliases"]:
            kind = "workbook_format_alias" if "workbook" in a["reason"].lower() else "byte_identical_member"
            c.execute("insert into member_aliases values(?,?,?,?,?,?)",
                      [kind, gr["edition"], a["member"], a["member_sha256"], a["table"], a["reason"]])
    for t in text_receipts:
        if t["status"] == "byte_identical_alias":
            c.execute("insert into member_aliases values(?,?,?,?,?,?)",
                      ["byte_identical_member", t["edition"], t["member"], t["member_sha256"], t["alias_table"],
                       "Byte-identical long-record file published under more than one CMS download"])

    # --- releases catalog (explicit year/quarter keys where the title pins them)
    c.execute("drop table if exists releases")
    c.execute("""create table releases(edition varchar primary key, release_year integer, release_letter varchar,
                 quarter_if_standard varchar, landing_page varchar)""")
    qmap = {"A": "Q1 (January)", "B": "Q2 (April)", "C": "Q3 (July)", "D": "Q4 (October)"}
    seen_ed = set()
    for tag, meta in exp.items():
        ed = meta["edition"]
        if ed in seen_ed: continue
        seen_ed.add(ed)
        year = None; m = re.search(r"(?:19|20)\d{2}", ed)
        if m: year = int(m.group())
        else:
            s = re.match(r"d(?:me)?[-_ ]?(\d{2})", ed, re.I)
            if s:
                y = int(s[1]); year = 1900 + y if y >= 90 else 2000 + y
        letter = None
        lm = re.fullmatch(r"DME[-_ ]?\d{2}[-_]?([A-D])", ed) or re.fullmatch(r"[dD]\d{2}_?[Jj][Aa][Nn]_?([a-dA-D])(?:\d*)?(?:\.zip)?", ed)
        if lm: letter = lm.group(1).upper()
        c.execute("insert into releases values(?,?,?,?,?)",
                  [ed, year, letter, qmap.get(letter), meta["landing_page"]])

    # --- normalized long view over every long-record table (explicit keys, raw strings preserved)
    passed = [t for t in text_receipts if t["status"] == "passed"]
    selects = []
    allcols = schema17  # superset ordering; schema16 lacks rural_indicator, schema9 lacks several
    for t in sorted(passed, key=lambda x: x["table"]):
        cols = t["columns"]
        sel = ", ".join((q(k) if k in cols else "NULL as " + q(k)) for k in allcols)
        trunc = (q("source_truncated_trailing_fields") if t.get("truncated_source_records")
                 else "'0' as " + q("source_truncated_trailing_fields"))
        selects.append(f"select '{t['table']}' as source_table, {sel}, source_edition, source_member, source_row, {trunc} from {q(t['table'])}")
    c.execute("drop view if exists fees_long")
    c.execute("create view fees_long as " + "\nunion all\n".join(selects))
    view_rows = c.execute("select count(*) from fees_long").fetchone()[0]
    table_rows = sum(t["rows"] for t in passed)
    assert view_rows == table_rows, (view_rows, table_rows)

    # --- rebuild _metadata/_columns with the datapond-build convention
    descriptions = {"sources": "One row per pinned CMS download in the recovered 2026-11-29 official inventory (107 edition pages / 125 ZIPs). archive_sha256 is the retrieved hash, verified equal to the pre-cleanup source locks.",
                    "member_aliases": "Alias ledger: byte-identical members published under multiple CMS downloads and verified workbook representations of selected CSVs. Aliases are never double-counted as coverage.",
                    "releases": "Edition catalog with explicit release keys. quarter_if_standard is stated only for plain A-D editions; revision/special editions (R, CARES, IFC, ...) keep their title verbatim.",
                    "source_members": "Complete member census of all 125 archives: every file in every ZIP with its sha256 and an explicit disposition (selected table, alias, reviewed TXT variant, document, retained alternative format)."}
    for tag, gr in grid_receipts.items():
        for t in gr["tables"]:
            descriptions[t["table"]] = (f"{gr['edition']} / {t['member']} - selected grid fee product; original CMS "
                                        f"cells, suppression and blanks preserved as text ({t['encoding']}).")
    for t in passed:
        descriptions[t["table"]] = (f"{t['edition']} / {t['member']} - tilde-delimited long-record fee file "
                                    f"({len(t['columns'])}-field CMS layout, source years {','.join(t['source_years'])}); "
                                    "exact source bytes round-trip verified.")
    c.execute("drop table if exists _metadata"); c.execute("drop table if exists _columns")
    ensure_metadata(c, descriptions=descriptions, source_url=INDEX_URL,
                    license="Public domain (U.S. government work); CMS attribution retained")
    # per-table source URLs (the exact CMS download each table came from)
    for tag, gr in grid_receipts.items():
        for t in gr["tables"]:
            c.execute("update _metadata set source_url=? where table_name=?", [gr["url"], t["table"]])
    for t in passed:
        c.execute("update _metadata set source_url=? where table_name=?", [t["url"], t["table"]])
    build_columns_table(c, join_hints={"hcpcs": "HCPCS code; joins across fee tables and other DMEPOS datasets",
                                       "source_edition": "joins releases.edition and sources.edition",
                                       "state": "two-letter state/territory code as published"})
    intro = [
        f"Source: [CMS DMEPOS Fee Schedule]({INDEX_URL}) - pinned 2026-11-29 official inventory "
        "(107 edition pages / 125 downloads; 121 pre-2026 archives).",
        "All fee values are original CMS strings (US dollars where the source column is a fee); nothing is cast, "
        "rounded or rescaled. Grid and long formats overlap by design; rates are not additive and do not establish "
        "individual coverage.",
        "The view `fees_long` unions every long-record table into one normalized table with explicit keys "
        "(year, hcpcs, modifier, second_modifier, jurisdiction, state, fee fields); fields absent from an era's "
        "layout are NULL.",
        "2026/2027 current products are separate live datasets: cms-dmepos-fees-2026 and cms-dmepos-fees-2027.",
    ]
    export_dictionary(c, ROOT / "DICTIONARY.md", title="cms-dmepos-fees-history data dictionary",
                      intro=intro, style="registry")
    c.execute("checkpoint"); c.close()
    print("FINALIZE COMPLETE", flush=True)


# ---------------------------------------------------------------- reconcile (lock verification + honest deltas)
def stage_reconcile(work: Path):
    hist = json.loads((LOCKS / "fees-history-source-lock.json").read_text())
    textlock = json.loads((LOCKS / "fee-text-source-lock.json").read_text())
    grid_receipts = {p.stem: json.loads(p.read_text()) for p in (work / "grid-receipts").glob("*.json")}
    text_receipts = [json.loads(p.read_text()) for p in (work / "text-receipts").glob("*.json")]
    c = connect(work)
    report = dict(checked_utc=utcnow(), grid={}, text={}, deltas={})

    # grid: every lock table present with identical rows; member hashes identical
    lock_tables = {t["table"]: t for t in hist["database"]["tables"]}
    built = {}
    for gr in grid_receipts.values():
        for t in gr["tables"]: built[t["table"]] = t
    missing = sorted(set(lock_tables) - set(built))
    extra = sorted(set(built) - set(lock_tables))
    mismatched = []
    for name, lt in lock_tables.items():
        bt = built.get(name)
        if not bt: continue
        dbrows = c.execute("select count(*) from " + q(name)).fetchone()[0]
        if bt["rows"] != lt["rows"] or dbrows != lt["rows"] or bt["member"] != lt["member"]:
            mismatched.append(dict(table=name, lock_rows=lt["rows"], built_rows=bt["rows"], db_rows=dbrows,
                                   lock_member=lt["member"], built_member=bt["member"]))
    lock_val = {(v["edition"],) : v for v in hist["source_validation"]}
    report["grid"] = dict(lock_tables=len(lock_tables), built_tables=len(built),
                          lock_rows=hist["database"]["rows"],
                          built_rows=sum(t["rows"] for t in built.values()),
                          missing_vs_lock=missing, extra_vs_lock=extra, mismatched=mismatched)
    assert not missing and not mismatched, (missing, mismatched)

    # grid member-level sha check against lock validation
    lock_members = {}
    for v in hist["source_validation"]:
        for t in v["tables"]:
            lock_members[t["table"]] = t["member_sha256"]
    sha_mism = [n for n, h in lock_members.items() if built.get(n, {}).get("member_sha256") not in (None, h)]
    report["grid"]["member_sha_mismatches"] = sha_mism
    assert not sha_mism, sha_mism

    # text: the 63 previously validated tables byte-identical; 6 aliases reproduced; new tables listed
    lv = textlock["source_validation"]["tables"]
    prev_pass = {t["table"]: t for t in lv if t["status"] == "passed"}
    prev_alias = [t for t in lv if t["status"] == "byte_identical_alias"]
    now_pass = {t["table"]: t for t in text_receipts if t["status"] == "passed"}
    now_alias = [t for t in text_receipts if t["status"] == "byte_identical_alias"]
    t_missing = sorted(set(prev_pass) - set(now_pass))
    t_mism = [n for n, t in prev_pass.items()
              if n in now_pass and (now_pass[n]["rows"] != t["rows"] or now_pass[n]["member_sha256"] != t["member_sha256"])]
    new_tables = sorted(set(now_pass) - set(prev_pass))
    alias_pairs_prev = {(t["member_sha256"], t["alias_table"]) for t in prev_alias}
    alias_pairs_now = {(t["member_sha256"], t["alias_table"]) for t in now_alias}
    report["text"] = dict(
        lock_tables=len(prev_pass), lock_rows=textlock["database"]["rows"], lock_aliases=len(prev_alias),
        built_tables=len(now_pass), built_rows=sum(t["rows"] for t in now_pass.values()),
        built_aliases=len(now_alias),
        missing_vs_lock=t_missing, mismatched_vs_lock=t_mism,
        new_tables_from_recorded_backlog=[
            dict(table=n, edition=now_pass[n]["edition"], member=now_pass[n]["member"], rows=now_pass[n]["rows"])
            for n in new_tables],
        prior_alias_pairs_reproduced=sorted(alias_pairs_prev & alias_pairs_now),
        prior_alias_pairs_changed=[dict(member_sha256=s, lock_alias_table=t,
                                        note="alias direction can differ when a previously disk-blocked file now "
                                             "ingests earlier in the fixed edition order; bytes are identical")
                                   for (s, t) in sorted(alias_pairs_prev - alias_pairs_now)],
        new_alias_pairs=sorted(alias_pairs_now - alias_pairs_prev))
    assert not t_missing and not t_mism, (t_missing, t_mism)

    # deltas vs the historical progress markers
    members = c.execute("select disposition, count(*) from source_members group by 1").fetchall()
    report["deltas"] = dict(
        historical_markers=dict(grid_tables=294, grid_rows=1408459, long_files=63, long_rows=7735668,
                                pending_long_files=42, txt_format_review=202, byte_identical_aliases=6),
        built_now=dict(grid_tables=len(built), grid_rows=report["grid"]["built_rows"],
                       long_tables=len(now_pass), long_rows=report["text"]["built_rows"],
                       long_aliases=len(now_alias),
                       member_census=dict(members)),
    )
    dump(work / "lock-reconciliation.json", report)
    shutil.copyfile(work / "lock-reconciliation.json", ROOT / "evidence" / "lock-reconciliation.json")
    c.close()
    print("RECONCILE COMPLETE", flush=True)
    print(json.dumps(report["deltas"], indent=1), flush=True)


def stage_compat(work: Path):
    """Re-serialize the database with STORAGE_VERSION v1.0.0.

    The released datapond clients pin duckdb 1.5.x (R duckdb 1.5.5); a file
    written by duckdb >= 2.x in its default storage format cannot be opened by
    them. Until the released clients ship duckdb >= 2.0, every published
    database must use storage v1.0.0. Views (fees_long) are carried by
    COPY FROM DATABASE and re-verified here.
    """
    db = work / "db" / DB_NAME
    tmp = work / "db" / ("compat-" + DB_NAME)
    if tmp.exists(): tmp.unlink()
    c = duckdb.connect(config={"threads": "2", "memory_limit": "2GiB",
                               "temp_directory": str(work / "db" / "spill")})
    c.execute(f"attach '{db}' as src (read_only)")
    c.execute(f"attach '{tmp}' as compat (STORAGE_VERSION 'v1.0.0')")
    c.execute("copy from database src to compat")
    c.execute("checkpoint compat")
    assert c.execute("select count(*) from compat.information_schema.tables "
                     "where table_type='VIEW'").fetchone()[0] == 1, "fees_long view missing after copy"
    src_counts = c.execute(r"select count(*), sum(row_count) from src._metadata where table_name not like '\_%' escape '\'").fetchone()
    dst_counts = c.execute(r"select count(*), sum(row_count) from compat._metadata where table_name not like '\_%' escape '\'").fetchone()
    assert src_counts == dst_counts, (src_counts, dst_counts)
    assert (c.execute("select count(*) from src.fees_long").fetchone()
            == c.execute("select count(*) from compat.fees_long").fetchone())
    for t in ["_source_rows", "sources", "member_aliases", "source_members", "releases"]:
        assert (c.execute(f"select count(*) from src.{t}").fetchone()
                == c.execute(f"select count(*) from compat.{t}").fetchone()), t
    c.close()
    os.replace(tmp, db)
    print("COMPAT COMPLETE: storage v1.0.0,", db.stat().st_size, "bytes", flush=True)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("stage", choices=["download", "grid", "text", "review", "finalize", "reconcile", "compat", "all"])
    ap.add_argument("--workdir", type=Path, default=Path("/home/inason/datapond-scratch/run-20261221-fable/dme-fees"))
    args = ap.parse_args()
    stages = (["download", "grid", "text", "review", "reconcile", "finalize", "compat"]
              if args.stage == "all" else [args.stage])
    for s in stages:
        print(f"=== STAGE {s} ===", flush=True)
        {"download": stage_download, "grid": stage_grid, "text": stage_text,
         "review": stage_review, "finalize": stage_finalize, "reconcile": stage_reconcile,
         "compat": stage_compat}[s](args.workdir)


if __name__ == "__main__":
    main()
