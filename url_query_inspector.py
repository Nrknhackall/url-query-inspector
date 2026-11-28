"""Inspect URL query parameters without making a network request."""

from __future__ import annotations

import argparse
import json
import re
import sys
from collections import Counter
from urllib.parse import parse_qsl, urlsplit

_BAD_ESCAPE = re.compile(r"%(?![0-9A-Fa-f]{2})")


def inspect_query(value: str) -> dict[str, object]:
    parsed = urlsplit(value)
    query = parsed.query if (parsed.scheme or parsed.netloc or "?" in value) else value
    pairs = parse_qsl(query, keep_blank_values=True, encoding="utf-8", errors="replace")
    counts = Counter(key for key, _ in pairs)
    return {
        "input": value,
        "parameters": [{"key": key, "value": item, "duplicate": counts[key] > 1, "blank": item == ""} for key, item in pairs],
        "duplicateKeys": sorted(key for key, count in counts.items() if count > 1),
        "blankValueCount": sum(item == "" for _, item in pairs),
        "malformedPercentEscapes": [match.start() for match in _BAD_ESCAPE.finditer(query)],
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Inspect decoded URL query parameters without making network requests.")
    parser.add_argument("value", help="URL or raw query string")
    args = parser.parse_args(argv)
    json.dump(inspect_query(args.value), sys.stdout, ensure_ascii=False, indent=2)
    sys.stdout.write("\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
