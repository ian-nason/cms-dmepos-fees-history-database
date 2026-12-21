# Changelog

## 1.0.1 (2026-12-21)

Database re-serialized with DuckDB storage version v1.0.0 so that readers on
duckdb 1.5.x (including the released R client) can open it. Content unchanged:
394 tables / 14,123,533 rows; only file size and hash differ. Supersedes the
first published revision.

## 1.0.0 (2026-12-21)

First public release: completion of the 2026-11-29 staged-but-never-published
historical fee work (run-20261221-fable, DME-fees carryover lane).

- Grid component rebuilt bit-for-bit against the pinned 2026-11-29 source
  lock: 294 tables / 1,408,459 rows from the 121 pre-2026 archives
  (editions 1998-2025), including the four verified XLSX format aliases and
  the 1999 BIFF grid mislabeled as CSV.
- Long-record component rebuilt and FINISHED: the 63 previously validated
  tilde-delimited files verified identical, plus the 42 files that stopped at
  the old 6 GiB disk preflight, with byte-identical aliases recorded in
  `member_aliases` and never double-counted.
- The recorded 202-entry TXT format review completed: every member of all
  125 archives has an explicit disposition in `source_members`.
- Normalized `fees_long` view over every long-record table with explicit keys.
- 2026/2027 current fee products remain separate live datasets
  (cms-dmepos-fees-2026, cms-dmepos-fees-2027); no overlap is introduced.
