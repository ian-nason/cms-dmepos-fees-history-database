# cms-dmepos-fees-history-database

Builder for the bounded historical CMS DMEPOS fee-schedule database:
every selected grid fee product from the 121 inventoried pre-2026 CMS
downloads (listed editions 1998-2025) plus every supported tilde-delimited
DMEPOS/PEN long-record fee file in the full pinned inventory (125 downloads,
through the 2026 editions), as one queryable DuckDB.

Published dataset: https://huggingface.co/datasets/Nason/cms-dmepos-fees-history-database

## What this is (and is not)

This is the completion of work staged on 2026-11-29 and recorded in the
registry evidence (`locks/` holds verbatim copies of the pinned inventory and
source locks). The product is defined by that recovered source inventory:

- 107 official edition pages / 125 downloads (`locks/fee-inventory-complete.json`),
- 121 pre-2026 archives with pinned SHA-256 (`locks/fees-history-source-lock.json`),
- 4 x 2026 archives with pinned SHA-256 (`locks/fees-2026-archives.json`),
- the recorded backlog this build finishes: 42 long-record files that
  previously stopped at a disk preflight, and 202 TXT members requiring
  format/distinctness review (`locks/fee-text-backlog.json`).

It is **not** an all-CMS backfill: no coverage is manufactured beyond the
inventory, and no missing quarter is inferred to be unavailable because it is
unlisted. The current 2026 and 2027 fee products are separate live datasets
(`cms-dmepos-fees-2026`, `cms-dmepos-fees-2027`); this product rebuilds no
2026 grid product and contains no 2027 content.

## Contents

| Component | Tables | What |
|---|---|---|
| Grid products | `fees_<edition>_<tag>_<n>` | Selected CSV/tab grid fee products, 1998-2025, original cells preserved; `_source_rows` reconstructs every source row verbatim |
| Long records | `text_<tag>_<memberhash>` | Tilde-delimited DMEPOS (16/17-field) and PEN (9-field) files; exact source bytes verified by SHA-256 round-trip |
| Normalized view | `fees_long` | Union of all long-record tables with explicit keys (`year`, `hcpcs`, `modifier`, `second_modifier`, `jurisdiction`, `state`, fee fields); era-absent fields are NULL |
| Accounting | `sources`, `member_aliases`, `source_members`, `releases` | Pinned download identities, alias ledger (never double-counted), complete member census with dispositions, explicit release keys |

Fee values are original CMS strings (US dollars where the source column is a
fee). Grid and long formats overlap; rates are not additive and do not
establish coverage.

## Reproduce

```bash
uv venv .venv && uv pip install -p .venv/bin/python -r requirements.txt
export LIBARCHIVE=/path/to/libarchive.so.13   # legacy ZIP compression in 1998-2005 archives
.venv/bin/python build_database.py download --workdir WORK   # plain requests; verifies pinned SHA-256
.venv/bin/python build_database.py grid     --workdir WORK
.venv/bin/python build_database.py text     --workdir WORK
.venv/bin/python build_database.py review   --workdir WORK
.venv/bin/python build_database.py reconcile --workdir WORK  # verifies against the 2026-11-29 locks
.venv/bin/python build_database.py finalize --workdir WORK
```

Then run `build_database.py compat --workdir WORK`: it re-serializes the
database with DuckDB `STORAGE_VERSION 'v1.0.0'`. **The released datapond
clients pin duckdb 1.5.x (R client duckdb 1.5.5), which cannot open files
written in the duckdb >= 2.x default storage format** - until the released
clients ship duckdb >= 2.0, every published database must use storage v1.0.0
(or be built with python duckdb < 2.1 pinned).

Any archive whose bytes differ from the pinned lock aborts the build loudly
(source drift is reported, never papered over). The grid and long-record
parsers are ports of the preserved 2026-11-29 staging builders; every
ingested table is verified cell-for-cell (grids) or byte-for-byte (long
records) against its source member.

## Checking for new source editions

`tools/check_source.py` compares the live CMS DMEPOS fee-schedule index
against the pinned inventory and reports new/changed edition pages. CMS posts
quarterly (A/B/C/D) editions and occasional revisions; an annual check (or
quarterly, aligned with CMS releases) is sufficient for this *historical*
product, whose scope only grows if a pre-2026 edition is re-issued. New
current-year editions belong to the live year products, not here. **No
scheduler is installed; running it is a deliberate decision.**

## Rights

U.S. government work; CMS government-work attribution and third-party
code-description notices are retained. Restricted or patient-level data were
never used. Fee schedules are administrative rate publications.
