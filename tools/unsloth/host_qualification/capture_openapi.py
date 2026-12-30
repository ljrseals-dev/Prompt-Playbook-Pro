#!/usr/bin/env python3
"""One-shot OpenAPI GET from an explicitly supplied loopback URL; no redirects."""
from __future__ import annotations

import argparse
import hashlib
import ipaddress
import json
import sys
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime, timezone


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


def is_loopback_url(value, allowed_paths=("/openapi.json",)):
    try:
        parsed = urllib.parse.urlsplit(value)
        if parsed.scheme not in {"http", "https"} or not parsed.hostname:
            return False
        if parsed.username or parsed.password or parsed.query or parsed.fragment:
            return False
        if parsed.path.rstrip("/") not in allowed_paths:
            return False
        host = parsed.hostname.lower()
        if host == "localhost":
            return True
        return ipaddress.ip_address(host).is_loopback
    except (ValueError, TypeError):
        return False


def _timestamp():
    return datetime.now(timezone.utc).isoformat(timespec="seconds").replace("+00:00", "Z")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--url", required=True, help="Explicit local OpenAPI URL ending in /openapi.json")
    parser.add_argument("--timeout", type=float, default=5.0)
    args = parser.parse_args()
    if not is_loopback_url(args.url):
        parser.error("URL must be a loopback address ending in /openapi.json, without credentials/query")
    if not 0.5 <= args.timeout <= 15:
        parser.error("timeout must be between 0.5 and 15 seconds")
    opener = urllib.request.build_opener(urllib.request.ProxyHandler({}), NoRedirect)
    request = urllib.request.Request(args.url, headers={"Accept": "application/json"}, method="GET")
    try:
        with opener.open(request, timeout=args.timeout) as response:
            body = response.read(8 * 1024 * 1024 + 1)
            status = response.status
            content_type = response.headers.get("Content-Type", "")
    except urllib.error.HTTPError as exc:
        print(json.dumps({"timestamp_utc": _timestamp(), "status": exc.code,
                          "content_type": exc.headers.get("Content-Type", ""),
                          "result": "HTTP error or redirect; no schema captured"}))
        return 2
    except (urllib.error.URLError, TimeoutError, OSError) as exc:
        print(json.dumps({"timestamp_utc": _timestamp(), "result": "unavailable",
                          "reason": type(exc).__name__}))
        return 2
    if len(body) > 8 * 1024 * 1024:
        print(json.dumps({"timestamp_utc": _timestamp(), "status": status,
                          "result": "rejected: schema exceeds 8 MiB"}))
        return 2
    try:
        schema = json.loads(body)
    except (UnicodeDecodeError, json.JSONDecodeError):
        print(json.dumps({"timestamp_utc": _timestamp(), "status": status,
                          "content_type": content_type,
                          "result": "rejected: response is not valid JSON"}))
        return 2
    if not isinstance(schema, dict) or not isinstance(schema.get("paths"), dict):
        print(json.dumps({"timestamp_utc": _timestamp(), "status": status,
                          "content_type": content_type,
                          "result": "rejected: OpenAPI paths object missing"}))
        return 2
    parsed = urllib.parse.urlsplit(args.url)
    result = {
        "timestamp_utc": _timestamp(),
        "base_url": f"{parsed.scheme}://{parsed.netloc}",
        "request_method": "GET",
        "request_path": parsed.path,
        "status": status,
        "content_type": content_type,
        "schema_sha256": hashlib.sha256(body).hexdigest(),
        "server_version": (schema.get("info") or {}).get("version"),
        "openapi": schema,
    }
    json.dump(result, sys.stdout, indent=2, sort_keys=True)
    sys.stdout.write(chr(10))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
