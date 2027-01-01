#!/usr/bin/env python3
"""Personal bridge: MADREEL/dian115 RSS -> LitePan automation webhook.

Single-user automation script. It polls the MADREEL (dian115) OpenAPI RSS
subscription through the official Python SDK (once developer access is
approved) and, when new shares appear, notifies a self-hosted LitePan
instance through its third-party notification webhook so LitePan can run
its media organization automation.

All secrets come from environment variables:
  DIAN115_API_KEY   MADREEL/dian115 OpenAPI key
  LITEPAN_URL       e.g. http://192.168.50.223:9211
  LITEPAN_API_KEY   LitePan open API key (lpk_api_...)
  POLL_INTERVAL     seconds between polls (default 1800)
"""

import json
import os
import time
import urllib.request


def notify_litepan(event: str, message: str) -> None:
    base = os.environ["LITEPAN_URL"].rstrip("/")
    req = urllib.request.Request(
        f"{base}/api/open/v1/automation/events",
        data=json.dumps({"event": event, "message": message}).encode(),
        headers={
            "Content-Type": "application/json",
            "Authorization": f"Bearer {os.environ['LITEPAN_API_KEY']}",
        },
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=30) as resp:
        print(f"LitePan notified: HTTP {resp.status}")


def poll_rss(seen: set) -> list:
    """Return new share items from the dian115 RSS subscription.

    Uses the official dian115_openapi SDK; imported lazily so the script
    can be inspected before developer approval grants SDK download.
    """
    from dian115_openapi import Dian115Client  # official SDK

    client = Dian115Client(api_key=os.environ["DIAN115_API_KEY"])
    items = client.rss_subscription(limit=50)
    return [i for i in items if i["share_id"] not in seen]


def main() -> None:
    seen: set = set()
    interval = int(os.environ.get("POLL_INTERVAL", "1800"))
    while True:
        try:
            new_items = poll_rss(seen)
            for item in new_items:
                seen.add(item["share_id"])
            if new_items:
                notify_litepan(
                    "dian115_new_shares",
                    f"{len(new_items)} new shares from dian115, please organize",
                )
        except Exception as exc:  # keep the personal script running
            print(f"poll failed: {exc}")
        time.sleep(interval)


if __name__ == "__main__":
    main()
