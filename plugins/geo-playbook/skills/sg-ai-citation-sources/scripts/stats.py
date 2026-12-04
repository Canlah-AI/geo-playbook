#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Canlah AI
"""Recount every number the sg-ai-citation-sources skill cites.

Source data: "Singapore GEO Citation Probes, September 2026 (ChatGPT and
Google AI Mode)", Canlah AI, CC BY 4.0, DOI 10.5281/zenodo.23005020,
https://canlah.ai/data/ai-citations-sg-2026/ ,
https://github.com/Canlah-AI/ai-citations-sg-2026 .

Usage:
    python3 stats.py [DATA_DIR] [--out FILE]

DATA_DIR is a local copy of the dataset (the folder that holds queries.csv,
citations.csv, page_types.csv, page_annotations.csv, chatgpt_answers.jsonl).
Without it, the five files are downloaded once from the published GitHub
repository at a pinned commit and kept in a cache folder
($XDG_CACHE_HOME or ~/.cache, then ai-citations-sg-2026/<commit>), which
later runs reuse. Output is JSON on stdout (or to --out).

Python 3 standard library only. The output is deterministic: run it twice on
the same files and you get the same JSON.

Counting unit: one citation = one distinct URL inside one answer (the
dataset's own unit). Headline numbers use only rows with official == "yes".
Round 1 (60 questions, ChatGPT + Google AI Mode) and round 2 (50 different
questions, ChatGPT only) are reported side by side, never added together.

Code licence: MIT (see LICENSE-CODE in this folder).
"""
import csv
import hashlib
import json
import os
import sys
import tempfile
import urllib.request
from collections import Counter, defaultdict

SCRIPT_VERSION = "1.1.0"
DATASET = {
    "title": "Singapore GEO Citation Probes, September 2026 (ChatGPT and Google AI Mode)",
    "version": "1.0",
    "publisher": "Canlah AI",
    "doi": "10.5281/zenodo.23005020",
    "doi_url": "https://doi.org/10.5281/zenodo.23005020",
    "page": "https://canlah.ai/data/ai-citations-sg-2026/",
    "repository": "https://github.com/Canlah-AI/ai-citations-sg-2026",
    "licence": "CC BY 4.0",
}
PINNED_COMMIT = "4aa62e9028cdeccb3900425fb0767eb638d7e2fd"
RAW_BASE = "https://raw.githubusercontent.com/Canlah-AI/ai-citations-sg-2026/%s/" % PINNED_COMMIT
FILES = ["queries.csv", "citations.csv", "page_types.csv",
         "page_annotations.csv", "chatgpt_answers.jsonl"]

# Call statuses. "ok" and "ok_no_citations" returned an answer; "error" and
# "rate_limited" are failed calls that returned nothing; "not_run_*" means the
# engine was not asked (Google AI Mode in round 2).
ANSWERED = ("ok", "ok_no_citations")


def call_failed(status):
    return status not in ANSWERED and not status.startswith("not_run")


# A share whose denominator is below this is flagged "small_sample": true.
SMALL_N = 30
TOP_K = 8

INDUSTRIES = ["dental_aesthetics", "family_law", "tuition_education", "b2b_saas", "ecommerce"]
SITE_TYPES = ["government", "public_nonprofit", "ugc_social", "google_internal",
              "commercial_media_other"]

# Round 1 questions carry one or more decision tags (a question can carry two).
R1_TAG_EN = {
    "价格": "price",
    "榜单": "best_list",
    "对比": "comparison",
    "资格/流程": "eligibility_or_process",
    "资格": "eligibility_or_process",
    "流程": "eligibility_or_process",
    "判断": "is_it_worth_it",
    "补救": "remedy",
    "购买渠道": "where_to_buy",
    "选型": "how_to_choose",
}
# Round 2 questions carry exactly one question family.
R2_FAMILY_EN = {
    "定义": "definition",
    "流程": "step_by_step",
    "统计": "statistic",
    "计算": "cost_for_my_case",
    "附近": "near_me",
    "单品测评": "is_x_good_review",
    "支柱": "complete_guide",
    "规则": "rules_and_legality",
    "清单": "checklist",
}
# Owner labels written by the annotators on the 92 round-1 page teardowns
# (column site_owner_teardown, Chinese). Mapped by prefix.
OWNER_PREFIX = [
    ("政府", "government_or_public"),
    ("品牌自建", "business_own_site"),    # "brand's own site" (vendor, chain, retailer)
    ("同行", "business_own_site"),        # "peer provider" (clinic, law firm, agency)
    ("本地零售商", "business_own_site"),  # "local retailer"
    ("第三方", "third_party_media_or_directory"),
    ("平台", "third_party_media_or_directory"),
]
TEARDOWN_TYPE_EN = {
    "article": "article",
    "pdp": "product_or_service_detail_page",
    "comparison": "comparison",
    "listicle": "best_list",
    "docs": "documentation_or_help",
    "registry": "official_register_or_fee_table",
    "profile": "profile_page",
    "qa": "one_question_one_page",
    "category": "category_page",
}


# ----------------------------------------------------------------- loading
def cache_dir():
    base = os.environ.get("XDG_CACHE_HOME") or os.path.join(os.path.expanduser("~"), ".cache")
    return os.path.join(base, "ai-citations-sg-2026", PINNED_COMMIT)


def fetch(data_dir):
    """Return (folder holding the five files, description of where they came from)."""
    if data_dir:
        return data_dir, "local"
    folder = cache_dir()
    os.makedirs(folder, exist_ok=True)
    for name in FILES:
        target = os.path.join(folder, name)
        if os.path.exists(target):
            continue
        with urllib.request.urlopen(RAW_BASE + name, timeout=60) as r:
            data = r.read()
        fd, part = tempfile.mkstemp(dir=folder, prefix=name + ".")
        with os.fdopen(fd, "wb") as f:
            f.write(data)
        os.replace(part, target)
    return folder, "downloaded from " + RAW_BASE


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        h.update(f.read())
    return h.hexdigest()


def read_csv(path):
    with open(path, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def read_jsonl(path):
    with open(path, encoding="utf-8") as f:
        return [json.loads(line) for line in f if line.strip()]


# ----------------------------------------------------------------- helpers
def share(n, of):
    out = {"n": n, "of": of, "pct": round(100.0 * n / of, 1) if of else None}
    if of < SMALL_N:
        out["small_sample"] = True
    return out


def type_mix(rows):
    """Site-type mix of a list of citation rows."""
    c = Counter(r["site_type"] for r in rows)
    total = len(rows)
    mix = {t: share(c.get(t, 0), total) for t in SITE_TYPES}
    mix["government_plus_public_nonprofit"] = share(
        c.get("government", 0) + c.get("public_nonprofit", 0), total)
    return {"citations": total, "questions": len({r["query_id"] for r in rows}), "mix": mix}


def top_domains(rows, k=TOP_K):
    by_dom = defaultdict(lambda: {"citations": 0, "questions": set(), "site_type": None})
    for r in rows:
        d = by_dom[r["reg_domain"]]
        d["citations"] += 1
        d["questions"].add(r["query_id"])
        d["site_type"] = r["site_type"]
    ranked = sorted(by_dom.items(), key=lambda kv: (-len(kv[1]["questions"]), -kv[1]["citations"], kv[0]))
    return [{"reg_domain": dom, "site_type": v["site_type"], "questions_citing": len(v["questions"]),
             "citations": v["citations"]} for dom, v in ranked[:k]]


def owner_of(label):
    for prefix, name in OWNER_PREFIX:
        if label.startswith(prefix):
            return name
    return "unlabelled" if not label else "other"


def teardown_type(label):
    head = label.split("（")[0].split("(")[0].strip()
    head = head.split("+")[0].strip()
    return TEARDOWN_TYPE_EN.get(head, head or "unlabelled")


def pct_list(s):
    return [float(x) for x in s.split(";") if x.strip()] if s else []


# ----------------------------------------------------------------- main
def main(argv):
    args = [a for a in argv if not a.startswith("--")]
    out_path = None
    if "--out" in argv:
        out_path = argv[argv.index("--out") + 1]
        args = [a for a in args if a != out_path]
    data_dir, source = fetch(args[0] if args else None)

    p = lambda name: os.path.join(data_dir, name)
    queries = read_csv(p("queries.csv"))
    cites_all = read_csv(p("citations.csv"))
    ptypes = read_csv(p("page_types.csv"))
    annots = read_csv(p("page_annotations.csv"))
    answers = read_jsonl(p("chatgpt_answers.jsonl"))

    Q = {q["query_id"]: q for q in queries}
    off = [c for c in cites_all if c["official"] == "yes"]
    r1g = [c for c in off if c["run_id"] == "r1" and c["engine"] == "chatgpt"]
    r1a = [c for c in off if c["run_id"] == "r1" and c["engine"] == "google_ai_mode"]
    r2g = [c for c in off if c["run_id"] == "r2" and c["engine"] == "chatgpt"]
    legs = {"r1_chatgpt": r1g, "r1_google_ai_mode": r1a, "r2_chatgpt": r2g}

    out = {}
    out["meta"] = {
        "dataset": DATASET,
        "script": "plugins/geo-playbook/skills/sg-ai-citation-sources/scripts/stats.py",
        "script_version": SCRIPT_VERSION,
        "data_source": source if source != "local" else "local copy",
        "pinned_commit_for_download": PINNED_COMMIT,
        "input_sha256": {name: sha256(p(name)) for name in FILES},
        "counting_unit": "one citation = one distinct URL inside one answer; official runs only unless a section says otherwise",
        "small_sample_threshold": "shares with a denominator below %d carry small_sample: true" % SMALL_N,
        "site_type_note": "site_type is the dataset's rule-based domain classification (not hand-checked). commercial_media_other mixes business sites, media, directories and review sites; the dataset does not split it further.",
    }

    # -------------------------------------------------- collection facts
    probed = Counter((q["round"], q["probed_at"]) for q in queries)
    receipts = Counter(a.get("model_receipt") or "not stored" for a in answers
                       if a.get("official") and a.get("status") in ANSWERED)
    failed = []
    for a in answers:
        if a.get("official") and call_failed(a.get("status", "")):
            failed.append({"query_id": a["query_id"], "engine": "chatgpt", "status": a["status"],
                           "error": a.get("error")})
    for q in queries:
        if call_failed(q["ai_mode_status"]):
            failed.append({"query_id": q["query_id"], "engine": "google_ai_mode",
                           "status": q["ai_mode_status"], "error": None})
    failed.sort(key=lambda x: (x["engine"], x["query_id"]))
    calls = {}
    for engine, col in (("chatgpt", "chatgpt_status"), ("google_ai_mode", "ai_mode_status")):
        st = [q[col] for q in queries if not q[col].startswith("not_run")]
        calls[engine] = {"made": len(st), "answered": sum(1 for x in st if x in ANSWERED),
                         "failed": sum(1 for x in st if call_failed(x))}
    locs = Counter(json.dumps(a.get("user_location"), sort_keys=True) for a in answers)
    out["collection"] = {
        "probed_at": [{"round": r, "probed_at": t, "questions": n} for (r, t), n in sorted(probed.items())],
        "engines": {
            "chatgpt": "OpenAI Responses API, model gpt-5.5 with the web_search tool, approximate location Singapore (rounds 1 and 2)",
            "google_ai_mode": "Google AI Mode through a third-party SERP API, gl=sg, hl=en (round 1 only)",
        },
        "chatgpt_model_receipts_answered_official_calls": dict(sorted(receipts.items())),
        "official_calls": calls,
        "failed_calls": failed,
        "failed_calls_note": "A failed call (connection error, timeout, rate limit) returned no answer. It is left out of every denominator below: it is 'not measured', not 'answered without citations'.",
        "chatgpt_user_locations": {k: v for k, v in sorted(locs.items())},
        "questions": {
            "total": len(queries),
            "by_round": dict(sorted(Counter(q["round"] for q in queries).items())),
            "by_round_language": {"%s_%s" % k: v for k, v in sorted(Counter((q["round"], q["language"]) for q in queries).items())},
            "per_industry_per_round": {"r1": 12, "r2": 10},
        },
        "note": "API results, not the consumer apps. Each question asked once in the official runs.",
    }

    # -------------------------------------------------- overview per leg
    def status_col(engine):
        return "chatgpt_status" if engine == "chatgpt" else "ai_mode_status"

    def answered(q, engine):
        return q[status_col(engine)] in ANSWERED

    LEG_RUN = {"r1_chatgpt": ("r1", "chatgpt"), "r1_google_ai_mode": ("r1", "google_ai_mode"),
               "r2_chatgpt": ("r2", "chatgpt")}

    overview = {}
    for leg, rows in legs.items():
        run, engine = LEG_RUN[leg]
        qs = [q for q in queries if q["round"] == run]
        ans = [q for q in qs if answered(q, engine)]
        with_cit = len({r["query_id"] for r in rows})
        overview[leg] = {
            "questions": len(qs),
            "status": dict(sorted(Counter(q[status_col(engine)] for q in qs).items())),
            "answered": len(ans),
            "failed_calls": sorted(q["query_id"] for q in qs if call_failed(q[status_col(engine)])),
            "answered_without_citations": sorted(q["query_id"] for q in qs if q[status_col(engine)] == "ok_no_citations"),
            "answered_by_industry": {ind: sum(1 for q in ans if q["industry"] == ind) for ind in INDUSTRIES},
            "answers_with_citations": share(with_cit, len(ans)),
            "citations": len(rows),
            "distinct_urls": len({r["url"] for r in rows}),
            "distinct_reg_domains": len({r["reg_domain"] for r in rows}),
            "mean_citations_per_answer_with_citations": round(len(rows) / with_cit, 2) if with_cit else None,
        }
    out["overview"] = overview

    # -------------------------------------------------- site-type mix
    st_mix = {}
    for leg, rows in legs.items():
        st_mix[leg] = {"all_industries": type_mix(rows)}
        for ind in INDUSTRIES:
            st_mix[leg][ind] = type_mix([r for r in rows if Q[r["query_id"]]["industry"] == ind])
    out["site_type_mix_by_industry"] = st_mix

    # -------------------------------------------------- by question type
    def r1_tags(qid):
        return sorted({R1_TAG_EN.get(t, t) for t in Q[qid]["intent_detail"].split(";") if t})

    by_type = {"note": "Round 1: decision questions, a question may carry two tags and is then counted under both. Round 2: one family per question; each family has 5 questions (one per industry) except rules_and_legality (8), definition (6) and is_x_good_review (6), because each industry's 10th question is filed under one of the nine families.",
               "r1": {}, "r2_chatgpt": {}}
    tag_q = defaultdict(set)
    for q in queries:
        if q["round"] == "r1":
            for t in r1_tags(q["query_id"]):
                tag_q[t].add(q["query_id"])
    for t in sorted(tag_q):
        qs = tag_q[t]
        by_type["r1"][t] = {
            "questions": len(qs),
            "industries": dict(sorted(Counter(Q[x]["industry"] for x in qs).items())),
        }
        for engine, rows_e in (("chatgpt", r1g), ("google_ai_mode", r1a)):
            rr = [r for r in rows_e if r["query_id"] in qs]
            by_type["r1"][t][engine] = dict(
                type_mix(rr),
                answered_questions=sum(1 for x in qs if answered(Q[x], engine)),
                citations_by_industry={ind: sum(1 for r in rr if Q[r["query_id"]]["industry"] == ind)
                                       for ind in INDUSTRIES},
                ugc_social_by_industry={ind: sum(1 for r in rr if Q[r["query_id"]]["industry"] == ind
                                                 and r["site_type"] == "ugc_social") for ind in INDUSTRIES},
            )
    fam_q = defaultdict(set)
    for q in queries:
        if q["round"] == "r2":
            fam_q[R2_FAMILY_EN.get(q["intent_family"], q["intent_family"])].add(q["query_id"])
    for f in sorted(fam_q):
        qs = fam_q[f]
        rows = [r for r in r2g if r["query_id"] in qs]
        by_type["r2_chatgpt"][f] = dict(type_mix(rows), questions_in_family=len(qs),
                                        questions_answered=sum(1 for x in qs if answered(Q[x], "chatgpt")),
                                        failed_calls=sorted(x for x in qs if call_failed(Q[x]["chatgpt_status"])),
                                        question_ids=sorted(qs))
    out["site_type_mix_by_question_type"] = by_type

    # -------------------------------------------------- language
    lang = {}
    for leg, rows in legs.items():
        lang[leg] = {l: type_mix([r for r in rows if Q[r["query_id"]]["language"] == l]) for l in ("en", "zh")}
    out["site_type_mix_by_language"] = lang

    # Like for like: the Chinese questions are not spread evenly, so compare
    # them with English questions from the same industries (round 1) or the
    # same question families (round 2).
    zh_ind = sorted({q["industry"] for q in queries if q["round"] == "r1" and q["language"] == "zh"})
    zh_fam = sorted({R2_FAMILY_EN.get(q["intent_family"], q["intent_family"])
                     for q in queries if q["round"] == "r2" and q["language"] == "zh"})
    fam_of = lambda qid: R2_FAMILY_EN.get(Q[qid]["intent_family"], Q[qid]["intent_family"])
    lfl = {"note": "Round 1 Chinese questions come only from the industries listed; round 2 Chinese questions only from the question families listed. English questions are restricted to the same industries or families.",
           "r1_industries_with_chinese_questions": zh_ind,
           "r2_families_with_chinese_questions": zh_fam}
    for leg, rows in legs.items():
        if leg.startswith("r1"):
            keep = [r for r in rows if Q[r["query_id"]]["industry"] in zh_ind]
        else:
            keep = [r for r in rows if fam_of(r["query_id"]) in zh_fam]
        lfl[leg] = {l: type_mix([r for r in keep if Q[r["query_id"]]["language"] == l]) for l in ("en", "zh")}
    out["site_type_mix_by_language_like_for_like"] = lfl

    # Government-class domains outside Singapore (for example US regulators).
    foreign = {}
    for leg, rows in legs.items():
        g = [r for r in rows if r["site_type"] == "government" and not r["reg_domain"].endswith(".sg")]
        foreign[leg] = {"citations": len(g),
                        "by_reg_domain": dict(sorted(Counter(r["reg_domain"] for r in g).items(), key=lambda kv: (-kv[1], kv[0])))}
    foreign["all_legs_citations"] = sum(v["citations"] for v in foreign.values())
    foreign["note"] = "The dataset's 'government' class includes non-Singapore government domains such as fda.gov. These are counted inside every government share in this file."
    out["government_domains_outside_singapore"] = foreign

    # -------------------------------------------------- engine overlap (r1)
    def overlap(industry=None):
        qids = sorted(q["query_id"] for q in queries if q["round"] == "r1" and (industry is None or q["industry"] == industry))
        su = sd = uu = ud = both = shared_any = 0
        for qid in qids:
            g = {r["url"] for r in r1g if r["query_id"] == qid}
            a = {r["url"] for r in r1a if r["query_id"] == qid}
            gd = {r["reg_domain"] for r in r1g if r["query_id"] == qid}
            ad = {r["reg_domain"] for r in r1a if r["query_id"] == qid}
            if g and a:
                both += 1
                if g & a:
                    shared_any += 1
            su += len(g & a); uu += len(g | a)
            sd += len(gd & ad); ud += len(gd | ad)
        # set level: domains cited anywhere in this question set by each engine
        G = {r["reg_domain"] for r in r1g if r["query_id"] in qids}
        A = {r["reg_domain"] for r in r1a if r["query_id"] in qids}
        return {
            "questions": len(qids),
            "questions_both_engines_cited": both,
            "questions_sharing_at_least_one_url": share(shared_any, both),
            "per_question_urls_shared": share(su, uu),
            "per_question_reg_domains_shared": share(sd, ud),
            "set_level_reg_domains_cited_by_both": share(len(G & A), len(G | A)),
            "set_level_shared_domains": sorted(G & A) if industry else None,
        }
    ov = {"all_industries": overlap()}
    ov["all_industries"].pop("set_level_shared_domains")
    for ind in INDUSTRIES:
        ov[ind] = overlap(ind)
    shared_dom_types = Counter()
    G = {r["reg_domain"]: r["site_type"] for r in r1g}
    A = {r["reg_domain"]: r["site_type"] for r in r1a}
    for d in set(G) & set(A):
        shared_dom_types[G[d]] += 1
    ov["all_industries"]["site_types_of_domains_cited_by_both"] = dict(sorted(shared_dom_types.items()))
    ov["note"] = "Round 1 only (round 2 did not run Google AI Mode). URLs compared as exact strings (as published, with utm_source=openai already removed); domains are registered domains. 'Per question' compares the two engines' answers to the same question and sums over questions; 'set level' compares all domains each engine cited across the question set."
    out["engine_overlap_r1"] = ov

    # -------------------------------------------------- top cited domains
    tops = {}
    for leg, rows in legs.items():
        tops[leg] = {ind: top_domains([r for r in rows if Q[r["query_id"]]["industry"] == ind]) for ind in INDUSTRIES}
    out["top_reg_domains_by_industry"] = {
        "note": "Ranked by number of distinct questions that cited the domain, then by citations. Each industry has 12 round-1 and 10 round-2 questions, so these are small counts. The dataset lists these domains publicly; appearing here is a count from one night, not a rating of any business.",
        "legs": tops,
    }

    # -------------------------------------------------- recurring sources
    rec = {}
    for leg, rows in legs.items():
        rec[leg] = {}
        for ind in INDUSTRIES:
            rr = [r for r in rows if Q[r["query_id"]]["industry"] == ind]
            qs_by_dom = defaultdict(set)
            typ = {}
            for r in rr:
                qs_by_dom[r["reg_domain"]].add(r["query_id"])
                typ[r["reg_domain"]] = r["site_type"]
            multi = [d for d, s in qs_by_dom.items() if len(s) >= 2]
            cit_multi = sum(1 for r in rr if r["reg_domain"] in multi)
            rec[leg][ind] = {
                "distinct_reg_domains": len(qs_by_dom),
                "domains_cited_in_2plus_questions": len(multi),
                "citations_going_to_those_domains": share(cit_multi, len(rr)),
                "site_types_of_those_domains": dict(sorted(Counter(typ[d] for d in multi).items())),
            }
    out["recurring_domains_within_industry"] = {
        "note": "A domain cited in two or more different questions of the same industry and leg.",
        "legs": rec,
    }

    # -------------------------------------------------- first-cited position
    first = {}
    for leg, rows in legs.items():
        p1 = [r for r in rows if r["position"] == "1"]
        first[leg] = type_mix(p1)
    first["note"] = "Site type of the citation in position 1 of each answer. ChatGPT position = order of first annotation in the answer text; AI Mode position = order of the returned source list."
    out["first_citation_site_type"] = first

    # -------------------------------------------------- forum / social
    ugc = {}
    for leg, rows in legs.items():
        u = [r for r in rows if r["is_ugc"] == "yes"]
        ugc[leg] = {
            "share": share(len(u), len(rows)),
            "by_reg_domain": dict(sorted(Counter(r["reg_domain"] for r in u).items(), key=lambda kv: (-kv[1], kv[0]))),
            "by_industry": dict(sorted(Counter(Q[r["query_id"]]["industry"] for r in u).items())),
            "questions": sorted({r["query_id"] for r in u}),
        }
    supp = [c for c in cites_all if c["run_id"] == "r2_rerun" and c["is_ugc"] == "yes"]
    ugc["r2_rerun_supplementary"] = {"citations": len(supp), "of": sum(1 for c in cites_all if c["run_id"] == "r2_rerun"),
                                     "questions": sorted({c["query_id"] for c in supp}),
                                     "reg_domains": sorted({c["reg_domain"] for c in supp})}
    out["forum_and_social"] = ugc

    # -------------------------------------------------- repeat-ask stability
    rerun = [c for c in cites_all if c["run_id"] == "r2_rerun"]
    rq = sorted({q["query_id"] for q in queries if q["round"] == "r2" and q["industry"] in ("dental_aesthetics", "b2b_saas", "ecommerce")})
    su = uu = sd = ud = ident = either = both_cited = 0
    ident_sizes = []
    per_ind = defaultdict(lambda: [0, 0, 0, 0])
    gov_a = gov_b = n_a = n_b = 0
    for qid in rq:
        a = {r["url"] for r in r2g if r["query_id"] == qid}
        b = {r["url"] for r in rerun if r["query_id"] == qid}
        ad = {r["reg_domain"] for r in r2g if r["query_id"] == qid}
        bd = {r["reg_domain"] for r in rerun if r["query_id"] == qid}
        su += len(a & b); uu += len(a | b); sd += len(ad & bd); ud += len(ad | bd)
        if a or b:
            either += 1
        if a and b:
            both_cited += 1
        if a == b and a:
            ident += 1
            ident_sizes.append(len(a))
        pi = per_ind[Q[qid]["industry"]]
        pi[0] += len(a & b); pi[1] += len(a | b); pi[2] += len(ad & bd); pi[3] += len(ad | bd)
    ra = [r for r in r2g if r["query_id"] in rq]
    out["repeat_ask_stability_r2"] = {
        "note": "30 round-2 questions (dental, B2B, e-commerce) asked a second time minutes later (run r2_rerun, supplementary). Same model, tool and location.",
        "questions": len(rq),
        "urls_repeated": share(su, uu),
        "reg_domains_repeated": share(sd, ud),
        "questions_with_citations_in_either_ask": either,
        "questions_with_citations_in_both_asks": both_cited,
        "questions_with_identical_url_set": share(ident, either),
        "identical_url_set_sizes": ident_sizes,
        "by_industry": {ind: {"urls_repeated": share(v[0], v[1]), "reg_domains_repeated": share(v[2], v[3])}
                        for ind, v in sorted(per_ind.items())},
        "site_type_mix_official_run": type_mix(ra),
        "site_type_mix_second_ask": type_mix(rerun),
    }

    # -------------------------------------------------- dental page types
    names = {t["page_type_id"]: t["name_en"] for t in ptypes}
    names.update({"maker": "Manufacturer / brand product page (label outside the 46 types)",
                  "booking": "Booking product page (label outside the 46 types)",
                  "gcard": "Google internal card (label outside the 46 types)"})
    dent = {}
    for leg, rows in legs.items():
        rr = [r for r in rows if Q[r["query_id"]]["industry"] == "dental_aesthetics"]
        labelled = [r for r in rr if r["page_type_id"]]
        c = Counter(r["page_type_id"] for r in labelled)
        dent[leg] = {
            "citations": len(rr),
            "labelled": len(labelled),
            "top_page_types": [dict(page_type_id=k, name_en=names.get(k, k), **share(v, len(rr)))
                               for k, v in sorted(c.items(), key=lambda kv: (-kv[1], kv[0]))[:6]],
        }
    dent["note"] = "Per-citation page types exist only for the dental and aesthetics industry (hand-labelled by the dataset authors). Other industries have no per-citation page type, so do not generalise these shares to them."
    out["dental_page_types"] = dent

    # -------------------------------------------------- page-type catalogue
    out["page_type_catalogue"] = {
        "types": len(ptypes),
        "by_evidence_tier": dict(sorted(Counter(t["evidence_tier"] for t in ptypes).items())),
        "tier_meaning": {"A": "measured on both engines in round 1", "B": "measured on ChatGPT only in round 2", "C": "seen only in an outside teardown, not measured"},
        "by_family": dict(sorted(Counter(t["family_en"] for t in ptypes).items())),
        "note": "Catalogue n values in page_types.csv mix units (see the dataset's stats.md section 2) and are not used as numbers here.",
    }

    # -------------------------------------------------- 92 page teardowns
    td = [a for a in annots if a["source"] == "r1_page_teardown"]

    def group(rows):
        owners = Counter(owner_of(a["site_owner_teardown"]) for a in rows)
        kinds = Counter(teardown_type(a["page_type_teardown"]) for a in rows)
        tab = [a for a in rows if a["has_table"] in ("yes", "no")]
        faq = [a for a in rows if a["has_faq"] in ("yes", "no")]
        pos = [min(pct_list(a["excerpt_pos_min_pct"])) for a in rows if pct_list(a["excerpt_pos_min_pct"])]
        n = len(rows)
        biz = [a for a in rows if owner_of(a["site_owner_teardown"]) == "business_own_site"]
        biz_kinds = Counter(teardown_type(a["page_type_teardown"]) for a in biz)
        return {
            "pages": n,
            "owner": {k: share(v, n) for k, v in sorted(owners.items(), key=lambda kv: (-kv[1], kv[0]))},
            "page_kind_of_business_own_site_pages": {k: share(v, len(biz)) for k, v in sorted(biz_kinds.items(), key=lambda kv: (-kv[1], kv[0]))},
            "page_kind": {k: share(v, n) for k, v in sorted(kinds.items(), key=lambda kv: (-kv[1], kv[0]))},
            "has_html_table": share(sum(1 for a in tab if a["has_table"] == "yes"), len(tab)),
            "has_faq_block": share(sum(1 for a in faq if a["has_faq"] == "yes"), len(faq)),
            "earliest_quoted_line_in_top_30pct": share(sum(1 for x in pos if x <= 30), len(pos)),
            "earliest_quoted_line_in_top_10pct": share(sum(1 for x in pos if x <= 10), len(pos)),
        }
    cb = {"chatgpt": "chatgpt_only", "google_ai_mode": "google_ai_mode_only", "chatgpt;google_ai_mode": "both_engines"}
    out["cited_page_teardowns_r1"] = {
        "note": "92 cited pages from round 1, annotated one by one by the dataset authors (an AI-assisted teardown, not individually re-checked by a person). A sample of cited pages, not all 474 distinct URLs, and the dataset does not describe it as random. Quote positions are estimated by eye as a share of page length. Owner labels are the annotators' free-text notes mapped by prefix: business_own_site = a page on a business's own site (the annotators' 'brand's own site', 'peer provider' and 'local retailer' labels: clinics, law firms, tuition centres and agencies, software vendors, brands, retailers); third_party_media_or_directory = media, review, ranking, directory and comparison-platform sites; government_or_public = government and public healthcare.",
        "all": group(td),
        "by_cited_by": {cb[k]: group([a for a in td if a["cited_by"] == k]) for k in sorted(cb)},
        "by_industry": {ind: group([a for a in td if a["industry"] == ind]) for ind in INDUSTRIES},
    }

    text = json.dumps(out, ensure_ascii=False, indent=2, sort_keys=False)
    if out_path:
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(text + "\n")
    else:
        sys.stdout.write(text + "\n")


if __name__ == "__main__":
    main(sys.argv[1:])
