#!/usr/bin/env python3
"""Check path.json before committing. Prints OK or the list of problems."""
import json
import re
import sys
from pathlib import Path

KINDS = {"code", "demo", "video", "images", "doc", "other"}
DATE = re.compile(r"^\d{4}-\d{2}-\d{2}$")


def main() -> int:
    path = Path(__file__).resolve().parent.parent / "path.json"
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except Exception as e:  # noqa: BLE001
        print(f"path.json is not valid JSON: {e}")
        return 1

    errors, warnings, ids = [], [], set()
    if not DATE.match(str(data.get("updated", ""))):
        errors.append("top-level 'updated' must be YYYY-MM-DD")

    for m in data.get("modules", []):
        for key in ("id", "name", "topics"):
            if key not in m:
                errors.append(f"module missing '{key}': {m.get('id')}")
        for t in m.get("topics", []):
            tid = t.get("id", "?")
            where = f"{tid} ({t.get('title', '')})"
            if tid in ids:
                errors.append(f"duplicate topic id {tid}")
            ids.add(tid)
            for key, typ in (("title", str), ("why", str), ("items", list), ("learning", bool),
                             ("project", str), ("learned", str), ("links", list), ("notes", str)):
                if not isinstance(t.get(key), typ):
                    errors.append(f"{where}: '{key}' must be {typ.__name__}")
            for i in t.get("items", []):
                if not isinstance(i.get("name"), str) or not isinstance(i.get("done"), bool):
                    errors.append(f"{where}: every item needs a 'name' and a true/false 'done'")
            lines = [s for s in str(t.get("learned", "")).split("\n") if s.strip()]
            if len(lines) > 5:
                warnings.append(f"{where}: 'learned' has {len(lines)} lines (aim for 4-5)")
            for link in t.get("links", []):
                if link.get("kind") not in KINDS:
                    errors.append(f"{where}: link kind must be one of {sorted(KINDS)}")
                if not str(link.get("url", "")).startswith("https://"):
                    errors.append(f"{where}: link url must start with https://")

    for w in warnings:
        print("warning:", w)
    if errors:
        print("\n".join(errors))
        return 1
    print("OK")
    return 0


if __name__ == "__main__":
    sys.exit(main())
