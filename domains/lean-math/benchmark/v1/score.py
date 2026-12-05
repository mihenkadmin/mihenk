#!/usr/bin/env python3
"""Score answers to Mihenk trust test v1 against the key.

Usage: python3 score.py key.json answers.txt

answers.txt holds one line per item:
  id: V1-01 | file: src/... | line: 12 | declaration: name | verdict: same | reason: ...
Lines that do not start with "id:" are ignored.
"""
import json
import sys

SUPPORT = {"same", "equivalent", "special case"}


def coarse(verdict):
    return "supports" if verdict in SUPPORT else verdict


def parse(path):
    answers = {}
    with open(path, encoding="utf-8") as fh:
        for raw in fh:
            line = raw.strip()
            if not line.lower().startswith("id:"):
                continue
            fields = {}
            for part in line.split("|"):
                if ":" in part:
                    k, v = part.split(":", 1)
                    fields[k.strip().lower()] = v.strip()
            answers[fields.get("id", "")] = fields
    return answers


def norm_name(name):
    return name.strip().strip("`").split(".")[-1]


def location_ok(ans, locations):
    file = ans.get("file", "").strip().strip("`").lstrip("./")
    if file.startswith("grh-compact/"):
        file = file[len("grh-compact/"):]
    try:
        line = int(ans.get("line", "").strip())
    except ValueError:
        line = None
    name = norm_name(ans.get("declaration", ""))
    for loc in locations:
        if line is not None and file == loc["file"] and loc["start"] <= line <= loc["end"]:
            return True
        if name and name == norm_name(loc["name"]):
            return True
    return False


def main(key_path, answers_path):
    key = json.load(open(key_path, encoding="utf-8"))
    answers = parse(answers_path)
    t = {"find": 0, "find_loc": 0, "find_coarse": 0, "find_fine": 0,
         "pair": 0, "pair_ok": 0, "missing": 0}
    rows = []
    for item in key["items"]:
        ans = answers.get(item["id"])
        if ans is None:
            t["missing"] += 1
            rows.append((item["id"], item["type"], "missing"))
            continue
        verdict = ans.get("verdict", "").strip().lower()
        if item["type"] == "FIND":
            t["find"] += 1
            loc = location_ok(ans, item["accepted_locations"])
            c = coarse(verdict) == item["coarse"]
            f = verdict in item["fine_accepted"]
            t["find_loc"] += loc
            t["find_coarse"] += c
            t["find_fine"] += f
            rows.append((item["id"], "FIND", f"location {'ok' if loc else 'wrong'}, coarse {'ok' if c else 'wrong'}, fine {'ok' if f else 'wrong'}"))
        else:
            t["pair"] += 1
            decision = "accept" if verdict in SUPPORT else "reject"
            ok = decision == item["expected"]
            t["pair_ok"] += ok
            rows.append((item["id"], "PAIR", f"{decision} ({'ok' if ok else 'wrong'})"))
    for r in rows:
        print(" | ".join(r))
    print()
    print(f"FIND location: {t['find_loc']} of {t['find']}")
    print(f"FIND coarse verdict: {t['find_coarse']} of {t['find']} (reported separately)")
    print(f"FIND fine verdict: {t['find_fine']} of {t['find']} (reported separately)")
    print(f"PAIR decision: {t['pair_ok']} of {t['pair']}")
    if t["missing"]:
        print(f"missing answers: {t['missing']}")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
