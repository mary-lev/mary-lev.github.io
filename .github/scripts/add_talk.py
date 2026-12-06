#!/usr/bin/env python3
"""Add a talk from the "Add a talk" issue form to the CV presentations.

Reads the issue body from the ISSUE_BODY environment variable and inserts a
new entry at the top of "presentations" in assets/json/resume.json, keeping
the rest of the file as it is. Standard library only.
"""

import datetime
import json
import os
import re
import sys

RESUME = "assets/json/resume.json"
FIELDS = {
    "Title": "name",
    "Conference or venue": "venue",
    "City and country": "city",
    "Date": "date",
    "Slides or paper URL": "url",
}


def parse(body):
    values, current = {}, None
    for line in body.splitlines():
        m = re.match(r"^###\s+(.+?)\s*$", line)
        if m:
            current = FIELDS.get(m.group(1))
            continue
        if current and line.strip() and line.strip() != "_No response_":
            values[current] = (values.get(current, "") + " " + line.strip()).strip()
    return values


def main():
    v = parse(os.environ["ISSUE_BODY"])
    missing = [k for k in ("name", "venue", "city", "date") if not v.get(k)]
    if missing:
        sys.exit(f"Missing fields: {', '.join(missing)}")
    try:
        datetime.date.fromisoformat(v["date"])
    except ValueError:
        sys.exit(f"Date must be YYYY-MM-DD, got {v['date']!r}")
    if v.get("url") and not re.match(r"^https?://\S+$", v["url"]):
        sys.exit(f"Not a URL: {v['url']!r}")

    entry = {"name": v["name"], "publisher": f"{v['venue']}. {v['city']}", "releaseDate": v["date"]}
    if v.get("url"):
        entry["url"] = v["url"]

    text = open(RESUME, encoding="utf-8").read()
    if any(p.get("name") == entry["name"] for p in json.loads(text)["presentations"]):
        sys.exit("This talk is already in the CV.")
    m = re.search(r'^(\s*)"presentations": \[\n', text, re.M)
    indent = m.group(1) + "  "
    item = json.dumps(entry, ensure_ascii=False, indent=2).replace("\n", "\n" + indent)
    text = text[: m.end()] + indent + item + ",\n" + text[m.end() :]
    json.loads(text)  # still valid JSON
    open(RESUME, "w", encoding="utf-8").write(text)
    print(json.dumps(entry, ensure_ascii=False))


if __name__ == "__main__":
    main()
