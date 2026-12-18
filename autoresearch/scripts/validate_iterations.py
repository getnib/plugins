#!/usr/bin/env python3
"""Validate an iterations.jsonl file for the autoresearch loop. Exit 0 if valid."""
import json, sys

REQUIRED = ("ts", "effort", "skill", "version", "commit", "what_changed", "metric_before", "metric_after", "unit", "kept", "evidence")

def validate(lines):
    errors = []
    seen = set()
    for i, line in enumerate(lines, 1):
        line = line.strip()
        if not line:
            continue
        try:
            row = json.loads(line)
        except Exception as e:
            errors.append(f"line {i}: bad JSON: {e}"); continue
        for k in REQUIRED:
            if k not in row or row[k] in (None, ""):
                errors.append(f"line {i}: missing {k}")
        if not isinstance(row.get("kept"), bool):
            errors.append(f"line {i}: kept must be true/false")
        key = (row.get("skill"), row.get("version"))
        if key in seen:
            errors.append(f"line {i}: duplicate skill/version {key}")
        seen.add(key)
    return errors

def main():
    path = sys.argv[1] if len(sys.argv) > 1 else "-"
    lines = open(path).read().splitlines() if path != "-" else sys.stdin.read().splitlines()
    errs = validate(lines)
    for e in errs: print(e)
    print(f"{len(lines)} lines, {len(errs)} errors")
    return 1 if errs else 0

if __name__ == "__main__":
    raise SystemExit(main())
