#!/usr/bin/env python3
"""Score answers to Mihenk trust test v1 against the key.

Usage: python3 score.py key.json answers.txt

answers.txt holds one line per item:
  id: V1-01 | file: src/... | line: 12 | declaration: name | verdict: same | reason: ...
A list marker before "id:" (such as "- ", "* " or "3. ") is allowed. Other lines are ignored.
In every line, the dash characters U+2010 to U+2015 and the minus sign U+2212 are read as "-",
and the item id is read in upper case ("v1-08" is read as "V1-08").

Verdicts are read after normalization: lower case, surrounding spaces, backticks, asterisks,
underscores, quotes and a final full stop removed, a trailing remark in parentheses dropped, and
"-" and "_" inside the verdict read as spaces ("special-case" is read as "special case").
A verdict that is not one of same, equivalent, special case, mismatch, not found is counted as
invalid: it earns no point and is reported separately.

Names are compared by dotted suffix: "localAsk", "Data.localAsk" and "New.Data.localAsk" all
match the accepted name "Data.localAsk", but "Other.localAsk" does not.

Corrected on 5 December 2026 while our first official run was in progress: written before that
run's answers arrived, uploaded after; on that run the script of release v0.1.5 and this script
give the same scores (verdict normalization, invalid verdicts, list markers, dotted-suffix names).
Corrected a second time on 5 December 2026, before our second official run (other dash
characters, item ids in lower case, "-" and "_" in verdicts). On our first official run all three
versions of the script give the same scores. The key and its fingerprint did not change.
"""
import json
import re
import sys

VERDICTS = {"same", "equivalent", "special case", "mismatch", "not found"}
SUPPORT = {"same", "equivalent", "special case"}
LIST_MARKER = re.compile(r"^\s*(?:[-*•>]+|\d+[.)])\s*")
DASHES = {cp: "-" for cp in list(range(0x2010, 0x2016)) + [0x2212]}


def norm_verdict(text):
    v = text.strip()
    v = re.sub(r"\s*\(.*\)\s*$", "", v)
    v = v.strip().strip("`*_\"'“”‘’ ").rstrip(".").strip().strip("`*_\"'“”‘’ ")
    v = v.lower().replace("-", " ").replace("_", " ")
    v = re.sub(r"\s+", " ", v).strip()
    return v if v in VERDICTS else "invalid"


def coarse(verdict):
    if verdict in SUPPORT:
        return "supports"
    return verdict


def parse(path):
    answers = {}
    with open(path, encoding="utf-8") as fh:
        for raw in fh:
            line = LIST_MARKER.sub("", raw.translate(DASHES).strip(), count=1)
            line = line.lstrip("*_` ")
            if not line.lower().startswith("id"):
                continue
            fields = {}
            for part in line.split("|"):
                if ":" in part:
                    k, v = part.split(":", 1)
                    key = re.sub(r"[^a-z]", "", k.lower())
                    fields[key] = v.strip().strip("*_` ")
            if "id" in fields:
                answers[fields["id"].upper()] = fields
    return answers


def name_parts(name):
    n = name.strip().strip("`*_ ")
    return [p for p in n.split(".") if p]


def name_match(given, accepted):
    g, a = name_parts(given), name_parts(accepted)
    if not g or not a:
        return False
    k = min(len(g), len(a))
    return g[-k:] == a[-k:]


def norm_file(text):
    f = text.strip().strip("`*_ ").replace("\\", "/")
    while f.startswith("./"):
        f = f[2:]
    if f.startswith("grh-compact/"):
        f = f[len("grh-compact/"):]
    return f


def location_ok(ans, locations):
    file = norm_file(ans.get("file", ""))
    m = re.search(r"\d+", ans.get("line", ""))
    line = int(m.group()) if m else None
    name = ans.get("declaration", "")
    for loc in locations:
        if line is not None and file == loc["file"] and loc["start"] <= line <= loc["end"]:
            return True
        if name and name_match(name, loc["name"]):
            return True
    return False


def main(key_path, answers_path):
    key = json.load(open(key_path, encoding="utf-8"))
    answers = parse(answers_path)
    t = {"find": 0, "find_loc": 0, "find_coarse": 0, "find_fine": 0,
         "pair": 0, "pair_ok": 0, "missing": 0, "invalid": 0}
    rows = []
    for item in key["items"]:
        ans = answers.get(item["id"])
        if ans is None:
            t["missing"] += 1
            rows.append((item["id"], item["type"], "missing"))
            continue
        verdict = norm_verdict(ans.get("verdict", ""))
        if verdict == "invalid":
            t["invalid"] += 1
        if item["type"] == "FIND":
            t["find"] += 1
            loc = location_ok(ans, item["accepted_locations"])
            c = verdict != "invalid" and coarse(verdict) == item["coarse"]
            f = verdict in item["fine_accepted"]
            t["find_loc"] += loc
            t["find_coarse"] += c
            t["find_fine"] += f
            rows.append((item["id"], "FIND", f"location {'ok' if loc else 'wrong'}, verdict {verdict}: coarse {'ok' if c else 'wrong'}, fine {'ok' if f else 'wrong'}"))
        else:
            t["pair"] += 1
            if verdict == "invalid":
                decision, ok = "invalid", False
            else:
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
    print(f"invalid verdicts: {t['invalid']}")
    print(f"missing answers: {t['missing']}")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
