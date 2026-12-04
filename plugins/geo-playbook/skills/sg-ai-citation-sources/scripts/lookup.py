#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Canlah AI
"""Find the measured questions closest to a user's buyer question and list
what ChatGPT and Google AI Mode cited for them.

Source data: "Singapore GEO Citation Probes, September 2026 (ChatGPT and
Google AI Mode)", Canlah AI, CC BY 4.0, DOI 10.5281/zenodo.23005020,
https://canlah.ai/data/ai-citations-sg-2026/ .

Usage:
    python3 lookup.py [DATA_DIR] --industry INDUSTRY [--type TYPE]
                      [--words "buyer question words"] [--top N]

    INDUSTRY  dental_aesthetics | family_law | tuition_education | b2b_saas | ecommerce
    TYPE      a round-1 tag (price, best_list, comparison, eligibility_or_process,
              is_it_worth_it, remedy, where_to_buy, how_to_choose) or a round-2
              family (definition, step_by_step, statistic, cost_for_my_case,
              near_me, is_x_good_review, complete_guide, rules_and_legality,
              checklist)
    --words   ranks the questions by how many of these words they share
    --top     how many questions to print (default 5)

DATA_DIR is a local copy of the dataset; without it, the files are downloaded
once from the published GitHub repository at the commit pinned in stats.py
and reused from the cache folder on later runs.

Each measured question was asked once in the official runs. What one answer
cited is a sample, not a ranking: when the same question was asked again
minutes later, only 53 of 222 distinct cited URLs appeared in both asks (see
stats.json, repeat_ask_stability_r2). Read the site-type mix, not the order of the URLs.

Python 3 standard library only. Code licence: MIT (see LICENSE-CODE in this
folder).
"""
import importlib.util
import os
import re
import sys
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
_spec = importlib.util.spec_from_file_location("sgstats", os.path.join(HERE, "stats.py"))
S = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(S)

ENGINE_LABEL = {"chatgpt": "ChatGPT", "google_ai_mode": "Google AI Mode"}
WORD = re.compile(r"[a-z0-9]+|[一-鿿]")
STOP = {"a", "an", "the", "in", "of", "for", "to", "and", "or", "is", "are", "do",
        "does", "i", "my", "me", "can", "how", "what", "which", "singapore", "sg"}


def question_types(q):
    if q["round"] == "r1":
        return sorted({S.R1_TAG_EN.get(t, t) for t in q["intent_detail"].split(";") if t})
    return [S.R2_FAMILY_EN.get(q["intent_family"], q["intent_family"])]


def words(text):
    return {w for w in WORD.findall(text.lower()) if w not in STOP}


def opt(argv, name, default=None):
    if name in argv:
        return argv[argv.index(name) + 1]
    return default


def main(argv):
    industry = opt(argv, "--industry")
    qtype = opt(argv, "--type")
    query_words = opt(argv, "--words", "")
    top = int(opt(argv, "--top", "5"))
    flag_values = {industry, qtype, query_words, str(top)}
    pos = [a for a in argv if not a.startswith("--") and a not in flag_values]
    if industry not in S.INDUSTRIES:
        sys.stderr.write("--industry must be one of: %s\n" % ", ".join(S.INDUSTRIES))
        return 2
    known_types = sorted(set(S.R1_TAG_EN.values()) | set(S.R2_FAMILY_EN.values()))
    if qtype is not None and qtype not in known_types:
        sys.stderr.write("--type must be one of: %s\n" % ", ".join(known_types))
        return 2

    data_dir, _ = S.fetch(pos[0] if pos else None)
    queries = S.read_csv(os.path.join(data_dir, "queries.csv"))
    cites = [c for c in S.read_csv(os.path.join(data_dir, "citations.csv")) if c["official"] == "yes"]

    pool = [q for q in queries if q["industry"] == industry]
    if qtype:
        pool = [q for q in pool if qtype in question_types(q)]
    want = words(query_words)
    scored = sorted(pool, key=lambda q: (-len(want & words(q["query"])), q["query_id"]))
    chosen = scored[:top]
    if not chosen:
        print("No measured question matches. Say 'not measured' for this industry and type.")
        return 0

    print("Measured questions (2026-09-23, Singapore; one ask each; API results):\n")
    mix = {}
    for q in chosen:
        print("%s  round %s  %s  [%s]" % (q["query_id"], q["round"][1], q["language"],
                                         ", ".join(question_types(q))))
        print("  Q: %s" % q["query"])
        for engine in ("chatgpt", "google_ai_mode"):
            if engine not in q["engines_run"].split(";"):
                print("  %s: not measured for this question" % ENGINE_LABEL[engine])
                continue
            status = q["chatgpt_status"] if engine == "chatgpt" else q["ai_mode_status"]
            if S.call_failed(status):
                print("  %s: call failed (%s), so not measured; not the same as no citations"
                      % (ENGINE_LABEL[engine], status))
                continue
            rows = sorted((c for c in cites if c["query_id"] == q["query_id"] and c["engine"] == engine),
                          key=lambda c: int(c["position"]))
            leg = "%s_%s" % (q["round"], engine)
            mix.setdefault(leg, Counter()).update(c["site_type"] for c in rows)
            if not rows:
                print("  %s: answered with no citations" % ENGINE_LABEL[engine])
                continue
            print("  %s: %d citations" % (ENGINE_LABEL[engine], len(rows)))
            for c in rows:
                pt = (" page_type=" + c["page_type_id"]) if c["page_type_id"] else ""
                print("    %s. [%s]%s %s" % (c["position"], c["site_type"], pt, c["url"]))
        print()

    print("Site-type mix of the citations above (counts, small sample):")
    for leg in sorted(mix):
        total = sum(mix[leg].values())
        parts = ", ".join("%s %d/%d" % (t, mix[leg][t], total) for t in S.SITE_TYPES if mix[leg][t])
        print("  %s: %s" % (leg, parts or "no citations"))
    if not mix:
        print("  none: every call for these questions failed")
    print("\nSource: Pang, H. (2026), Singapore GEO Citation Probes, September 2026, Canlah AI. "
          "CC BY 4.0, https://doi.org/10.5281/zenodo.23005020")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
