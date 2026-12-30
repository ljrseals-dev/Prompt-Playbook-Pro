#!/usr/bin/env python3
"""One-shot, read-only GET of the pinned Studio /api/liveness route on loopback."""
from __future__ import annotations

import argparse
import json
import sys
import urllib.error
import urllib.request
from datetime import datetime, timezone

try:
    from .capture_openapi import NoRedirect, is_loopback_url
except ImportError:
    from capture_openapi import NoRedirect, is_loopback_url


def redact_liveness(payload):
    if not isinstance(payload, dict):
        return {"status": "unavailable: unexpected response shape"}
    private_keys = {"desktop_owner", "studio_root_id", "username", "user", "token", "api_key", "secret"}
    return {key: value for key, value in payload.items() if key.lower() not in private_keys}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--url", required=True, help="Explicit local liveness URL ending in /api/liveness")
    parser.add_argument("--timeout", type=float, default=3.0)
    args = parser.parse_args()
    if not is_loopback_url(args.url, allowed_paths=("/api/liveness",)):
        parser.error("URL must be loopback and end in /api/liveness; credentials/query are forbidden")
    if not 0.5 <= args.timeout <= 10:
        parser.error("timeout must be between 0.5 and 10 seconds")
    opener = urllib.request.build_opener(urllib.request.ProxyHandler({}), NoRedirect)
    request = urllib.request.Request(args.url, headers={"Accept": "application/json"}, method="GET")
    try:
        with opener.open(request, timeout=args.timeout) as response:
            body = response.read(64 * 1024 + 1)
            status = response.status
            content_type = response.headers.get("Content-Type", "")
    except urllib.error.HTTPError as exc:
        print(json.dumps({"timestamp_utc": datetime.now(timezone.utc).isoformat(timespec="seconds").replace("+00:00", "Z"),
                          "status": exc.code, "content_type": exc.headers.get("Content-Type", ""),
                          "result": "HTTP error or redirect"}))
        return 2
    except (urllib.error.URLError, TimeoutError, OSError) as exc:
        print(json.dumps({"timestamp_utc": datetime.now(timezone.utc).isoformat(timespec="seconds").replace("+00:00", "Z"),
                          "result": "unavailable", "reason": type(exc).__name__}))
        return 2
    if len(body) > 64 * 1024:
        print(json.dumps({"timestamp_utc": datetime.now(timezone.utc).isoformat(timespec="seconds").replace("+00:00", "Z"),
                          "status": status, "result": "rejected: response exceeds 64 KiB"}))
        return 2
    try:
        payload = json.loads(body)
    except (UnicodeDecodeError, json.JSONDecodeError):
        print(json.dumps({"timestamp_utc": datetime.now(timezone.utc).isoformat(timespec="seconds").replace("+00:00", "Z"),
                          "status": status, "content_type": content_type,
                          "result": "response is not valid JSON"}))
        return 2
    json.dump({"timestamp_utc": datetime.now(timezone.utc).isoformat(timespec="seconds").replace("+00:00", "Z"),
               "status": status, "content_type": content_type,
               "liveness": redact_liveness(payload)}, sys.stdout, indent=2, sort_keys=True)
    sys.stdout.write(chr(10))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
