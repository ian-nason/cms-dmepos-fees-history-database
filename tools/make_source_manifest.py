"""Assemble evidence/source-manifest.json from download receipts and checkpoints."""
from pathlib import Path
import json, os, sys

ROOT = Path(__file__).resolve().parent.parent
WORK = Path(os.environ.get("DME_FEES_WORK", "/home/inason/datapond-scratch/run-20261221-fable/dme-fees"))


def main():
    receipts = sorted((WORK / "sources").glob("*.receipt.json"))
    files = []
    for p in receipts:
        r = json.loads(p.read_text())
        files.append(dict(edition=r["edition"], landing_page=r["landing_page"], url=r["url"],
                          sha256=r["sha256"], bytes=r["bytes"], retrieved_utc=r["retrieved_utc"],
                          http_status=r["http_status"],
                          matches_pinned_2026_11_29_lock=r["matches_pinned_lock"]))
    assert len(files) == 125 and all(f["matches_pinned_2026_11_29_lock"] for f in files)
    grid = json.loads((WORK / "grid-checkpoint.json").read_text())
    text = json.loads((WORK / "text-checkpoint.json").read_text())
    review = json.loads((WORK / "review-checkpoint.json").read_text())
    recon = json.loads((WORK / "lock-reconciliation.json").read_text())
    manifest = dict(
        dataset_id="cms-dmepos-fees-history",
        source_release=dict(
            publisher="Centers for Medicare & Medicaid Services (CMS), DMEPOS Fee Schedule",
            inventory="Pinned 2026-11-29 official inventory: 107 edition pages / 125 downloads "
                      "(locks/fee-inventory-complete.json); every archive re-retrieved by plain request "
                      "and verified byte-identical to the pre-cleanup source locks.",
            scope="Listed editions 1998-2025 grid products; tilde long-record files through the 2026 "
                  "editions. NOT an all-CMS backfill; current 2026/2027 grid products are separate "
                  "live datasets (cms-dmepos-fees-2026, cms-dmepos-fees-2027).",
        ),
        source_files=files,
        build_metadata=json.loads((ROOT / "evidence" / "build-receipt.json").read_text()),
        coverage=dict(
            grid=dict(tables=grid["tables"], rows=grid["rows"], editions="1998-2025 (121 archives)"),
            long_records=dict(tables=text["tables"], rows=text["rows"],
                              byte_identical_aliases=text["aliases"]),
            member_census=review["dispositions"],
            last_rebuilt="2026-12-21",
        ),
        quality_results=dict(
            lock_reconciliation=dict(
                grid_tables_identical_to_2026_11_29_lock=recon["grid"]["lock_tables"],
                grid_member_sha_mismatches=recon["grid"]["member_sha_mismatches"],
                text_tables_identical_to_lock=recon["text"]["lock_tables"],
                text_new_tables_from_recorded_backlog=len(recon["text"]["new_tables_from_recorded_backlog"]),
            ),
            per_member_validation="grids: cell-for-cell re-select equality + full source-row audit "
                                  "reconstruction; long records: SHA-256 byte round-trip including "
                                  "line endings and terminal DOS EOF markers",
        ),
        quality_failures=[],
        rights=dict(license="U.S. government works; CMS and third-party code-description notices apply",
                    license_link="https://www.usa.gov/government-works",
                    note="Fee schedules are administrative rate publications; no patient-level or "
                         "restricted data; fee inclusion does not establish coverage."),
    )
    out = ROOT / "evidence" / "source-manifest.json"
    out.write_text(json.dumps(manifest, indent=2) + "\n")
    print("wrote", out)


if __name__ == "__main__":
    main()
