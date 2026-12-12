#!/usr/bin/env python3
"""Route six screening answers to a tier and item set.

Usage: route.py answers.json    (or - for stdin)
answers.json is either the answers object itself or {"routing_answers": {...}}.
Exit codes: 0 routed (including out of scope), 1 bad input.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

from w1lib import route


def main() -> int:
    if len(sys.argv) != 2:
        print(__doc__, file=sys.stderr)
        return 1
    try:
        raw = sys.stdin.read() if sys.argv[1] == "-" else \
            Path(sys.argv[1]).read_text(encoding="utf-8")
        data = json.loads(raw)
        result = route(data.get("routing_answers", data))
    except (OSError, ValueError) as exc:
        print(f"route: {exc}", file=sys.stderr)
        return 1
    result["item_count"] = len(result["item_ids"])
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
