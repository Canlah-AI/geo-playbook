#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Canlah AI
"""Check that every number in this skill's text matches references/stats.json.

Usage:
    python3 check_numbers.py

Two checks:
1. Every row of the ledger in references/findings.md (| What | Value | keys |)
   is recomputed from stats.json. A value is "n/N (p%)" for one key that
   holds a share, "a of b" for two keys that hold plain numbers, or a plain
   number for one key. A key is a path through stats.json separated by "/";
   a part written [field=value] picks the list item whose field equals value.
2. Every "n/N" and "n of N" pair written in SKILL.md and in the prose of
   findings.md must appear in the ledger, and a "(p%)" written right after
   "n/N" or "n of N" must equal n/N rounded to one decimal.
3. Every other "n (p%)" (a count followed by a percentage, no denominator
   written) must match a share in the ledger with the same n and p.

Not checked: bare counts with no percentage and no denominator (for example
"YouTube 13" or a question count in a table label). Each of those has its
own ledger row with its key, so check them by reading the ledger.

Prints OK, or one line per problem and exits with status 1.
Python 3 standard library only. Code licence: MIT.
"""
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
STATS = os.path.join(ROOT, "references", "stats.json")
LEDGER = os.path.join(ROOT, "references", "findings.md")
TEXTS = [os.path.join(ROOT, "SKILL.md"), LEDGER]

SELECT = re.compile(r"\[(\w+)=(.+)\]")
PAIR = re.compile(r"(?<![\w./-])(\d+)(?:/| of )(\d+)(?![\w/])")
PAIR_PCT = re.compile(r"(?<![\w./-])(\d+)(?:/| of )(\d+) \((\d+(?:\.\d)?)%\)")
COUNT_PCT = re.compile(r"(?<![\w./-])(\d+) \((\d+(?:\.\d)?)%\)")


def resolve(data, path):
    node = data
    for part in path.split("/"):
        m = SELECT.fullmatch(part)
        if m:
            node = next(x for x in node if str(x.get(m.group(1))) == m.group(2))
        elif isinstance(node, list):
            node = node[int(part)]
        else:
            node = node[part]
    return node


def render(data, keys):
    if len(keys) == 1:
        v = resolve(data, keys[0])
        if isinstance(v, dict):
            out = "%d/%d" % (v["n"], v["of"])
            if v["pct"] is not None:
                out += " (%s%%)" % v["pct"]
            if v.get("small_sample"):
                out += " *(small)*"
            return out, (v["n"], v["of"])
        return str(v), None
    a, b = resolve(data, keys[0]), resolve(data, keys[1])
    return "%s of %s" % (a, b), (a, b)


def main():
    data = json.load(open(STATS, encoding="utf-8"))
    problems, pairs, ledger_lines, count_pcts = [], set(), set(), set()
    for i, line in enumerate(open(LEDGER, encoding="utf-8"), 1):
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) != 3 or not cells[2].startswith("`") or cells[2] == "`stats.json` key":
            continue
        ledger_lines.add(i)
        keys = [k.strip().strip("`") for k in cells[2].split(" ; ")]
        try:
            want, pair = render(data, keys)
        except (KeyError, IndexError, StopIteration, ValueError) as e:
            problems.append("findings.md:%d key not found: %s (%r)" % (i, cells[2], e))
            continue
        if cells[1] != want:
            problems.append("findings.md:%d value %r, stats.json gives %r" % (i, cells[1], want))
        if pair:
            pairs.add(pair)
            if pair[1]:
                count_pcts.add((pair[0], "%.1f" % (100.0 * pair[0] / pair[1])))

    for path in TEXTS:
        name = os.path.basename(path)
        for i, line in enumerate(open(path, encoding="utf-8"), 1):
            if path == LEDGER and i in ledger_lines:
                continue
            spans = [m.span() for m in PAIR.finditer(line)]
            for m in COUNT_PCT.finditer(line):
                if any(a <= m.start() < b for a, b in spans):
                    continue
                if (int(m.group(1)), "%.1f" % float(m.group(2))) not in count_pcts:
                    problems.append("%s:%d %s matches no share in the ledger" % (name, i, m.group(0)))
            for m in PAIR.finditer(line):
                pair = (int(m.group(1)), int(m.group(2)))
                if pair not in pairs:
                    problems.append("%s:%d %s is not in the ledger" % (name, i, m.group(0)))
            for m in PAIR_PCT.finditer(line):
                n, of, pct = int(m.group(1)), int(m.group(2)), m.group(3)
                if of and "%.1f" % (100.0 * n / of) != "%.1f" % float(pct):
                    problems.append("%s:%d %s: percentage should be %.1f" % (name, i, m.group(0), 100.0 * n / of))

    if problems:
        print("\n".join(problems))
        return 1
    print("OK: %d ledger rows, %d distinct pairs; every n/N, n of N and n (p%%) in SKILL.md and findings.md traced to stats.json"
          % (len(ledger_lines), len(pairs)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
