#!/usr/bin/env python3
"""
Free CLI tool for IPv4/IPv6 Geolocation, ASN, and WHOIS lookups.
Powered by https://wtsmyip.com (No API key required).
"""

import json
import sys
import urllib.parse
import urllib.request

BASE_URL = "https://wtsmyip.com/api"


def fetch_json(url: str) -> dict:
    req = urllib.request.Request(
        url,
        headers={"Accept": "application/json", "User-Agent": "wtsmyip-cli/1.0"},
    )
    with urllib.request.urlopen(req, timeout=10) as resp:
        return json.loads(resp.read().decode("utf-8"))


def main() -> None:
    target = sys.argv[1].strip() if len(sys.argv) > 1 else ""

    if not target:
        data = fetch_json(f"{BASE_URL}/ip")
    elif target.upper().startswith("AS") and target[2:].isdigit():
        data = fetch_json(f"{BASE_URL}/asn/{urllib.parse.quote(target.upper())}")
    elif any(c.isalpha() for c in target) and "." in target and ":" not in target:
        data = fetch_json(f"{BASE_URL}/whois?domain={urllib.parse.quote(target)}")
    else:
        data = fetch_json(f"{BASE_URL}/ip/{urllib.parse.quote(target)}")

    print(json.dumps(data, indent=2))


if __name__ == "__main__":
    main()
