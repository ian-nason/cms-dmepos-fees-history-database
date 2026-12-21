"""Bounded freshness check for the historical DMEPOS fee product.

Compares the live CMS DMEPOS fee-schedule index against the pinned
2026-11-29 inventory (locks/fee-inventory-complete.json) and reports:

  * pre-2026 edition pages whose landing pages have disappeared or whose
    download links changed (would affect THIS historical product), and
  * new edition pages (DME27+ etc.), which belong to the live per-year
    products, never to this one.

Plain requests only; one GET of the index page. No scheduler is installed
anywhere - run deliberately (annually, or quarterly with CMS releases).
Exit codes: 0 unchanged / 2 new current-year pages only / 3 historical drift.
"""
from pathlib import Path
import json, re, sys
import requests

ROOT = Path(__file__).resolve().parent.parent
INDEX = "https://www.cms.gov/medicare/payment/fee-schedules/dmepos-fee-schedule"


def main() -> int:
    inv = json.loads((ROOT / "locks" / "fee-inventory-complete.json").read_text())
    pinned_pages = {e["url"].rstrip("/") for e in inv}
    r = requests.get(INDEX, timeout=(20, 60))
    r.raise_for_status()
    live = {("https://www.cms.gov" + m if m.startswith("/") else m).rstrip("/")
            for m in re.findall(r'href="([^"]*dme[^"]*)"', r.text, re.I)
            if re.search(r"/dme\d{2}", m) or "dmepos-fee-schedule/" in m}
    missing = sorted(p for p in pinned_pages if p not in live)
    new = sorted(u for u in live if u not in pinned_pages)
    historical_new = [u for u in new if not re.search(r"dme2[7-9]|dme[3-9]\d", u)]
    print(json.dumps(dict(index=INDEX, pinned_pages=len(pinned_pages),
                          live_dme_links=len(live), pinned_pages_not_linked=missing,
                          new_links=new, new_links_possibly_historical=historical_new), indent=2))
    if historical_new or missing:
        print("HISTORICAL DRIFT: review before any rebuild; scope changes only "
              "if a pre-2026 edition was re-issued.", file=sys.stderr)
        return 3
    if new:
        print("New current-year pages only: these belong to the live per-year "
              "fee products, not to this historical product.", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
