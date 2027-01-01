#!/usr/bin/env python3
"""Display an exact bounded UTF-8 source range; never attest semantic reading.

No network, execution of source contents, or state mutation. Protected ranges must
be supplied by the caller from a source map; this is not a credential/key detector.
"""
import argparse
import hashlib
import json
from pathlib import Path
import re
import sys


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("source", type=Path)
    p.add_argument("--expected-sha256", required=True)
    p.add_argument("--start", type=int)
    p.add_argument("--end", type=int)
    p.add_argument("--index-only", action="store_true")
    p.add_argument("--max-bytes", type=int, default=12000)
    p.add_argument("--exclude", action="append", default=[], metavar="START:END")
    a = p.parse_args()
    if not re.fullmatch(r"[0-9a-fA-F]{64}", a.expected_sha256):
        p.error("Expected SHA-256 must contain exactly 64 hexadecimal characters")
    raw = a.source.read_bytes()
    sha = hashlib.sha256(raw).hexdigest()
    if sha != a.expected_sha256.lower():
        p.error("Source hash mismatch; no source content displayed")
    raw.decode("utf-8", errors="strict")
    lines = raw.splitlines(keepends=True)
    result = {
        "source": str(a.source.resolve()),
        "sha256": sha,
        "bytes": len(raw),
        "line_count": len(lines),
        "semantic_reading_attested": False,
        "state_written": False,
    }
    exclusions = []
    for value in a.exclude:
        m = re.fullmatch(r"([0-9]+):([0-9]+)", value)
        if not m:
            p.error("Excluded range must use START:END")
        first, last = map(int, m.groups())
        if not 1 <= first <= last <= len(lines):
            p.error("Excluded range is outside this exact source")
        exclusions.append((first, last))
    if a.index_only:
        if a.start is not None or a.end is not None:
            p.error("Index-only does not accept start/end")
        result["status"] = "INDEX_ONLY_NOT_READ"
    else:
        if a.start is None or a.end is None:
            p.error("Provide both start and end, or use index-only")
        if not 1 <= a.start <= a.end <= len(lines):
            p.error("Requested inclusive range is outside this exact source")
        if not 1 <= a.max_bytes <= 32768:
            p.error("max-bytes must be between 1 and 32768")
        if a.end - a.start + 1 > 600:
            p.error("Range exceeds 600 lines; request smaller bounded units")
        if any(a.start <= last and a.end >= first for first, last in exclusions):
            p.error("Requested range overlaps a protected range; no content displayed")
        body = b"".join(lines[a.start - 1:a.end])
        if len(body) > a.max_bytes:
            p.error("Range exceeds max-bytes; reduce end. Nothing was truncated or displayed")
        offset = sum(map(len, lines[:a.start - 1]))
        result.update({
            "status": "DISPLAY_REQUESTED_READING_NOT_ATTESTED",
            "line_range_inclusive": [a.start, a.end],
            "byte_range_half_open": [offset, offset + len(body)],
            "slice_sha256": hashlib.sha256(body).hexdigest(),
            "text": body.decode("utf-8"),
        })
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    try:
        main()
    except (OSError, UnicodeError) as exc:
        print(json.dumps({"error": str(exc), "semantic_reading_attested": False}), file=sys.stderr)
        raise SystemExit(2)
