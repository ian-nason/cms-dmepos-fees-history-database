"""Bounded freshness check for the historical DMEPOS fee product.

Signals (plain requests only; one index GET + three ranged GETs):

1. NEW edition links on the live CMS DMEPOS fee-schedule index that are not in
   the pinned 2026-11-29 inventory. A new DME27+ (current-year) link belongs to
   the live per-year products, never to this historical one. A new link that
   looks pre-2027 means a historical edition was (re)published - review it.
2. Sample pinned downloads (oldest / middle / newest grid archive) re-fetched
   by ranged GET and compared to the pinned byte sizes - detects silent
   retro-republication of historical archives.

Pinned page URLs use legacy CMS paths and are NOT expected to appear verbatim
in today's index markup; their absence alone is not drift (the downloads are
pinned by SHA-256 in locks/ and in the published `sources` table).

No scheduler is installed anywhere - run deliberately (annually, or quarterly
with CMS releases). Exit codes: 0 nothing new / 2 new current-year links only /
3 historical signal (new pre-2027 link, or a pinned sample archive changed).
"""
from pathlib import Path
import json, re, sys
import requests

ROOT = Path(__file__).resolve().parent.parent
INDEX = "https://www.cms.gov/medicare/payment/fee-schedules/dmepos/dmepos-fee-schedule"
# oldest, middle, newest pre-2026 grid archives (url, pinned bytes)
SAMPLES = [
    ("https://www.cms.gov/medicare/medicare-fee-for-service-payment/dmeposfeesched/downloads/dme98_d.zip", None),
    ("https://www.cms.gov/files/zip/dme20-d.zip", None),
    ("https://www.cms.gov/files/zip/dme25-d.zip", None),
]


def main() -> int:
    inv = json.loads((ROOT / "locks" / "fee-inventory-complete.json").read_text())
    pinned_pages = {e["url"].rstrip("/") for e in inv}
    pinned_downloads = {d["url"]: None for e in inv for d in e["downloads"]}
    lock = json.loads((ROOT / "locks" / "fees-history-source-lock.json").read_text())
    import hashlib
    by_tag = {Path(f["path"]).stem: f["bytes"] for f in lock["files"]}
    sizes = {d: by_tag.get(hashlib.sha256(d.encode()).hexdigest()[:12]) for d in pinned_downloads}

    r = requests.get(INDEX, timeout=(20, 60)); r.raise_for_status()
    live = {("https://www.cms.gov" + m if m.startswith("/") else m).rstrip("/")
            for m in re.findall(r'href="([^"]+)"', r.text)
            if "dmepos-fee-schedule/" in m or "dmepos-fee-schedule-items/" in m}
    new = sorted(u for u in live if u not in pinned_pages)
    current_year = [u for u in new if re.search(r"/dme(2[7-9]|[3-9]\d)(\b|[^0-9])", u)]
    possibly_historical = [u for u in new if u not in current_year]

    sample_drift = []
    for url, _ in SAMPLES:
        want = sizes.get(url)
        resp = requests.get(url, headers={"Range": "bytes=0-0"}, timeout=(20, 60))
        total = resp.headers.get("Content-Range", "/?").split("/")[-1]
        ok = resp.status_code in (200, 206) and (want is None or str(want) == total)
        if not ok:
            sample_drift.append(dict(url=url, status=resp.status_code,
                                     live_bytes=total, pinned_bytes=want))

    print(json.dumps(dict(index=INDEX, pinned_pages=len(pinned_pages),
                          live_edition_links=len(live), new_links=new,
                          new_current_year_links=current_year,
                          new_possibly_historical_links=possibly_historical,
                          pinned_sample_drift=sample_drift), indent=2))
    if possibly_historical or sample_drift:
        print("HISTORICAL SIGNAL: review before any rebuild; scope changes only "
              "if a pre-2026 edition was re-issued or replaced.", file=sys.stderr)
        return 3
    if current_year:
        print("New current-year pages only: these belong to the live per-year "
              "fee products, not to this historical product.", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
