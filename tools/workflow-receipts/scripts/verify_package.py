#!/usr/bin/env python3
"""Check a ZIP and every member against a separately delivered manifest."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import stat
import sys
from zipfile import BadZipFile, ZipFile
from validate_handoff import byte_record, relative_name


def match(stream, size, checksum):
    seen = 0
    digest = sha256()
    while chunk := stream.read(65536):
        seen += len(chunk)
        if seen > size:
            return False
        digest.update(chunk)
    return seen == size and digest.hexdigest() == checksum


def verify(path, manifest):
    package = manifest["package"]
    if not byte_record(package) or path.stat().st_size != package["bytes"]:
        raise ValueError("Archive size or manifest metadata mismatch")
    with path.open("rb") as stream:
        if not match(stream, package["bytes"], package["sha256"]):
            raise ValueError("Archive SHA-256 mismatch")
    prefix = manifest.get("member_prefix", manifest.get("skill", "") + "/")
    if prefix and (not prefix.endswith("/") or not relative_name(prefix[:-1])):
        raise ValueError("Invalid manifest prefix")
    entries = manifest["members"]
    if not isinstance(entries, dict) or not entries:
        raise ValueError("Empty or invalid inventory")
    expected = {}
    for name, record in entries.items():
        if not relative_name(name) or not byte_record(record):
            raise ValueError("Invalid manifest member")
        expected[prefix + name] = record
    with ZipFile(path) as archive:
        names = archive.namelist()
        if len(names) != len(set(names)) or set(names) != set(expected):
            raise ValueError("ZIP inventory mismatch or duplicate name")
        for info in archive.infolist():
            name = info.filename
            mode = stat.S_IFMT(info.external_attr >> 16)
            if not relative_name(name) or mode not in (0, stat.S_IFREG) or info.flag_bits & 1:
                raise ValueError("Unsupported ZIP member: " + name)
            rec = expected[name]
            if info.file_size != rec["bytes"]:
                raise ValueError("Member size mismatch: " + name)
            with archive.open(info) as stream:
                if not match(stream, rec["bytes"], rec["sha256"]):
                    raise ValueError("Member digest mismatch: " + name)
    return {"archive_sha256":package["sha256"], "archive_bytes":package["bytes"],
            "members_verified":len(expected), "evidence_class":"byte_identity"}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archive", type=Path)
    parser.add_argument("manifest", type=Path)
    args = parser.parse_args()
    try:
        result = verify(args.archive, json.loads(args.manifest.read_bytes()))
    except (KeyError, TypeError, ValueError, OSError, BadZipFile, RuntimeError) as exc:
        print(json.dumps({"error":str(exc)}), file=sys.stderr)
        return 1
    print(json.dumps(result, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
