---
name: sg-ai-citation-sources
description: Look up which kinds of sources ChatGPT and Google AI Mode cited for Singapore buyer questions like the user's, using the open AI Citations SG 2026 dataset (110 questions in five industries, asked on 2026-09-23), and turn that source mix into what to publish on the business's own site and where to get listed or corrected. Use when a Singapore business or its agency asks what ChatGPT or Google AI cites for questions in its category; which sites to get listed on to show up in AI answers; whether to write a price guide, comparison, definition, checklist, process or near-me page; whether Reddit, YouTube or forums matter for AI answers; why AI answers keep citing government pages (MOH, the courts, IRAS, MOE, CPF) instead of businesses; or for any dental and aesthetics, family law, tuition, B2B SaaS or e-commerce question about AI-answer sources in Singapore. For crawler access, identity checks, baselines and monthly retests, use the geo-playbook skill.
license: CC-BY-4.0
metadata:
  homepage: https://canlah.ai/data/ai-citations-sg-2026/
  dataset-doi: 10.5281/zenodo.23005020
  repository: https://github.com/Canlah-AI/geo-playbook
  version: 1.1.0
---

# Singapore AI Citation Sources · agent guide

Give this skill a Singapore business's category and one buyer question. It finds the closest measured questions in the open AI Citations SG 2026 dataset, reads which kinds of sources ChatGPT and Google AI Mode cited for them, and turns that into two lists: what to publish on the business's own site, and where to get listed or corrected.

The idea in one sentence: **find out which kinds of pages the engines already read for this kind of question, then put correct facts on those kinds of pages.** 先看这类问题 AI 引的是哪类网页，再把正确的事实放到那类网页上。

## Where every number comes from

State this context next to every number you give the user. A number without its leg, date and subset is not allowed.

- **Dataset:** Pang, H. (2026). *Singapore GEO Citation Probes, September 2026 (ChatGPT and Google AI Mode)*, v1.0. Canlah AI. CC BY 4.0. DOI [10.5281/zenodo.23005020](https://doi.org/10.5281/zenodo.23005020). Page: https://canlah.ai/data/ai-citations-sg-2026/
- **When:** both rounds on 2026-09-23 (Singapore time): round 1 (R1) at 00:10, round 2 (R2) at 01:05.
- **ChatGPT:** OpenAI Responses API, `gpt-5.5` with web search, approximate location Singapore. The model receipt reads `gpt-5.5-2026-04-23` on 108 of 108 answered official calls.
- **Google AI Mode:** through a third-party SERP API, `gl=sg`. **R1 only.** For R2, AI Mode is "not measured", which is not the same as "not cited".
- **Failed calls:** 2 official ChatGPT calls failed (R1-TUI-10, a connection error; R2-TUI-07, a read timeout) and 1 AI Mode call was rate-limited (R1-TUI-03). All three are tuition questions. A failed call returned no answer, so it is "not measured", not "answered without citations", and it is left out of every denominator.
- **Questions:** five industries (dental and aesthetics, family law, tuition, B2B SaaS, e-commerce). R1: 60 buying-decision questions, 12 per industry, 6 in Chinese. R2: 50 questions in nine question types, 10 per industry, 5 in Chinese.
- **Counting:** one citation = one distinct URL in one answer, official runs only. R1 ChatGPT: 307 citations; 59 of 59 answered calls had citations (1 call failed). R1 AI Mode: 219 citations; 55 of 59 (1 call rate-limited). R2 ChatGPT: 241 citations; 47 of 49 (1 call failed). **R1 and R2 are never added together.**
- **Site types** are the dataset's rule-based domain classes, not hand-checked: *government* (`.gov.sg`, other `.gov`, and a few listed sites such as `healthhub.sg`; it also holds a few foreign regulators such as the US `fda.gov`, 8 citations across the three legs), *public* (public hospitals, public universities, statutory, professional and non-profit bodies), *forum/social* (Reddit, YouTube, Facebook, LinkedIn, Medium and similar), *Google cards* (`google.com` pages: AI Mode's own cards and Shopping product cards), and *commercial* (everything else: business sites, media, directories and review sites together; the dataset does not split this class).
- **Small:** a share is marked *(small)* when its denominator is under 30 citations or it comes from fewer than 10 questions. Read small shares as direction only.
- **Recount it:** `python3 scripts/stats.py [DATA_DIR] --out references/stats.json` recomputes every number here (Python 3 standard library; with no folder it downloads the published files at a pinned commit once, caches them, and records their sha256). `python3 scripts/check_numbers.py` confirms that every n/N, every n of N and every count with a percentage in this file matches `references/stats.json`. `references/findings.md` lists every number, bare counts included, with its key.

## Ground rules (every step)

1. **Quote numbers as n/N with leg, date and subset.** For example: "R1 ChatGPT, dental, 12 questions, 2026-09-23: 38 of 50 citations went to government or public bodies." Never give a bare percentage.
2. **A source mix, not a ranking.** Each question was asked once. When 30 R2 questions were asked again minutes later, only 53 of 222 distinct cited URLs appeared in both asks. Never say a site "ranks first" or "always gets cited".
3. **Describe what was cited, not why.** The data shows which sources appeared. It does not show how either engine chooses. Do not explain results with claims about the engines' internals.
4. **Say "not measured" when it is.** Outside Singapore, outside the five industries, Google AI Mode in R2, Perplexity, Copilot, the consumer apps: none of these were measured. A nearby industry may be used as a hypothesis only, labelled as such.
5. **Business domains are examples, not ratings.** `lookup.py` prints the URLs each answer cited, including clinics, firms, schools and brands. Treat them as examples of page types from one night. Anything that names or compares competitors is for the user's internal use, not public material.
6. **Never promise citations, rankings or timelines.** Promise only what the user controls: the pages published, the listings corrected, the questions re-asked.
7. **Frequency is not cause.** The page features below (tables, FAQ blocks, early answers) are how often cited pages had them. The dataset has no uncited pages to compare against, so they are patterns to copy, not proof.

## Step 1 · Intake

Ask, in one message (pre-fill what you can see on the business's site):

- What the business sells, and in which Singapore industry.
- The buyer question, in the buyer's own words and language (English or Chinese). Up to five questions is fine; run steps 2–5 per question.
- Which engine matters most to them, if any (ChatGPT, Google AI Mode, or both).
- Whether the industry is regulated (licence, advertising rules). If yes, the copy rules in the geo-playbook skill's `references/sides-and-compliance.md` apply before you draft anything.

## Step 2 · Map the industry

| The business is… | Use the measured industry | Notes |
|---|---|---|
| Dental clinic, aesthetic clinic | `dental_aesthetics` | Only industry with hand-labelled page types per citation |
| Family lawyer (divorce, custody, maintenance) | `family_law` | Other areas of law: not measured; use as a hypothesis only |
| Tuition centre, enrichment, private education | `tuition_education` | |
| B2B software (CRM, HR, payroll, accounting, helpdesk and similar) | `b2b_saas` | |
| Online shop, consumer products, retail | `ecommerce` | AI Mode returned citations for 10 of 12 questions here |
| Anything else | none | Say "not measured". Offer the closest industry as a labelled hypothesis, and suggest measuring the user's own questions (geo-playbook skill, step 3) |

## Step 3 · Classify the question

| The question looks like… | Type | Measured in |
|---|---|---|
| "How much does X cost", "price of X" | `price` | R1, both engines (22 questions) |
| "Best X in Singapore", "top 5 X" | `best_list` | R1, both engines (22 questions; AI Mode answered 21) |
| "X vs Y", "which is better" | `comparison` | R1, both engines (12 questions, 5 of them B2B SaaS) |
| "Am I eligible", "how do I apply / file / claim" | `eligibility_or_process` | R1, both engines (10 questions, 7 of them family law) |
| "What is X" | `definition` | R2, ChatGPT only (6 questions) |
| "Steps to…", "how to do X" | `step_by_step` | R2, ChatGPT only (5) |
| "What should I prepare / checklist for X" | `checklist` | R2, ChatGPT only (5) |
| "Complete guide to X" | `complete_guide` | R2, ChatGPT only (5; 1 call failed) |
| "Is it legal / what are the rules for X" | `rules_and_legality` | R2, ChatGPT only (8) |
| "How much will it cost in my case" | `cost_for_my_case` | R2, ChatGPT only (5) |
| "What percentage / how many…" | `statistic` | R2, ChatGPT only (5) |
| "X near <MRT or area>" | `near_me` | R2, ChatGPT only (5) |
| "Is <brand or provider> good, reviews" | `is_x_good_review` | R2, ChatGPT only (6) |

R1 also has four tags with 1 to 3 questions each (`is_it_worth_it`, `remedy`, `where_to_buy`, `how_to_choose`). Too few to read: mention them only with that label, or leave them out. A question can carry two R1 tags; it is then counted under both.

## Step 4 · Read what was cited

1. **Industry row**: Table A below.
2. **Question-type row**: Table B below. The two tables are separate cuts of the same answers. Do not multiply or combine them.
3. **Closest measured questions**: run
   `python3 scripts/lookup.py [DATA_DIR] --industry <industry> [--type <type>] --words "<the buyer's question>"`
   It prints the closest measured questions, every URL each engine cited for them with its site type (and page type for dental), and the mix. Use it to show the user real examples of the kinds of pages that were cited. It is one ask per question: a sample, not a ranking.
4. Note the engine gap (finding 1) and the stability caveat (finding 6) in every brief.

## Step 5 · Turn the mix into actions

Use the "What to do" section below. Every action is a practice that follows from the source mix. None of them is a measured outcome, so do not attach a number to the result of doing it.

## Step 6 · Write the brief

```
Question: "<buyer's words>" · Industry: <mapped, or not measured> · Type: <type> · Language: <en/zh>
Closest measured questions: <ids from lookup.py>
What was cited (AI Citations SG 2026, 2026-09-23, Singapore, API results, one ask per question):
- ChatGPT, <round>, <subset, n questions>: <mix as n/N>
- Google AI Mode, R1, <subset, n questions>: <mix as n/N> | not measured
On your own site: <pages to publish or fix, with the page type>
Get listed or corrected: <kinds of third-party pages, with examples from the data where they are public bodies, platforms, directories or media>
Check: re-ask these questions on both engines, more than once, before and after (see geo-playbook, step 3 and step 7)
Source: Pang, H. (2026), Singapore GEO Citation Probes, September 2026, Canlah AI, CC BY 4.0, https://doi.org/10.5281/zenodo.23005020
```

## Findings · engines and industries

### 1. The two engines cited different sources (R1, 60 questions)

- Question by question, ChatGPT and AI Mode shared 19 of 507 cited URLs (3.7%) and 31 of 403 registered domains (7.7%).
- Of the 54 questions both engines answered with sources, 18 shared at least one URL.
- Across the whole question set, 27 of 275 domains (9.8%) were cited by both engines at least once: 19 commercial, 7 government, 1 public.
- E-commerce: 0 of 95 URLs shared; none of the 10 questions both engines answered shared a URL *(small)*. B2B SaaS: 1 of 94 URLs shared, in 1 of 11 questions *(small)*.

So plan for each engine separately. One page can serve both, but check both.

### 2. Industry: share of citations by site type (Table A)

Each industry has 12 R1 and 10 R2 questions. Tuition has one fewer answered question on each leg (11 R1 ChatGPT, 11 R1 AI Mode, 9 R2 ChatGPT) because of the three failed calls. R1 and R2 use different questions, so compare columns with care.

| Industry | R1 ChatGPT: government + public | R1 AI Mode: government + public | R1 AI Mode: commercial | R1 AI Mode: forum/social | R1 AI Mode: Google cards | R2 ChatGPT: government + public |
|---|---|---|---|---|---|---|
| Dental and aesthetics | 38/50 (76.0%) | 7/52 (13.5%) | 39/52 (75.0%) | 2/52 (3.8%) | 4/52 (7.7%) | 30/43 (69.8%) |
| Family law | 48/60 (80.0%) | 15/52 (28.8%) | 36/52 (69.2%) | 1/52 (1.9%) | 0/52 (0.0%) | 50/59 (84.7%) |
| Tuition | 17/74 (23.0%) | 5/48 (10.4%) | 37/48 (77.1%) | 5/48 (10.4%) | 1/48 (2.1%) | 26/44 (59.1%) |
| B2B SaaS | 6/55 (10.9%) | 0/40 (0.0%) | 24/40 (60.0%) | 16/40 (40.0%) | 0/40 (0.0%) | 34/61 (55.7%) |
| E-commerce | 8/68 (11.8%) | 0/27 (0.0%) *(small)* | 9/27 (33.3%) *(small)* | 6/27 (22.2%) *(small)* | 12/27 (44.4%) *(small)* | 19/34 (55.9%) |
| All five | 117/307 (38.1%) | 27/219 (12.3%) | 145/219 (66.2%) | 30/219 (13.7%) | 17/219 (7.8%) | 159/241 (66.0%) |

- In R1 family law, government sites alone took 46 of 60 ChatGPT citations (76.7%).
- R1 ChatGPT cited no forum/social page and no Google card in any industry (0 of 307).
- R2 ChatGPT sent more to government + public than R1 ChatGPT (159/241 against 117/307). The two rounds asked different questions, so the two shares are not comparable and say nothing about change over time.

## Findings · question types

### 3. Question type: share of citations by site type (Table B)

R1, both engines (a question with two tags counts under both):

| Type (questions) | ChatGPT | Google AI Mode |
|---|---|---|
| Price (22) | government + public 40/99 (40.4%); commercial 59/99 (59.6%) | government + public 6/83 (7.2%); commercial 73/83 (88.0%) |
| Best-list (22; 16 of them tuition or e-commerce; AI Mode answered 21) | commercial 120/148 (81.1%); government + public 28/148 (18.9%) | commercial 46/73 (63.0%); forum/social 11/73 (15.1%); Google cards 10/73 (13.7%) |
| Comparison (12; 5 of them B2B SaaS) | commercial 36/52 (69.2%); forum/social 0/52 (0.0%) | forum/social 15/41 (36.6%); commercial 23/41 (56.1%) |
| Eligibility or process (10; 7 of them family law) | government + public 46/48 (95.8%) | government + public 20/46 (43.5%); commercial 23/46 (50.0%) |

On R1 comparison questions, all 15 AI Mode forum/social citations came from B2B SaaS (10) and e-commerce (5) questions. The 4 dental comparison questions had none, and the 1 tuition comparison question had no AI Mode citations at all.

R2, ChatGPT only (5 to 8 questions per type, so every row is *(small)* by question count):

| Type (questions; answered; answered with citations) | Government + public | Commercial |
|---|---|---|
| Definition (6; 6; 5) | 17/18 (94.4%) | 1/18 (5.6%) |
| Step-by-step (5; 5; 5) | 34/36 (94.4%) | 2/36 (5.6%) |
| Checklist (5; 5; 4) | 20/21 (95.2%) | 1/21 (4.8%) |
| Complete guide (5; 4, 1 call failed; 4) | 29/35 (82.9%) | 6/35 (17.1%) |
| Rules and legality (8; 8; 8) | 31/40 (77.5%) | 9/40 (22.5%) |
| Cost for my case (5; 5; 5) | 15/23 (65.2%) | 8/23 (34.8%) |
| Statistic (5; 5; 5) | 7/11 (63.6%) | 3/11 (27.3%) |
| Near-me (5; 5; 5) | 2/30 (6.7%) | 28/30 (93.3%) |
| Is-X-good review (6; 6; 6) | 4/27 (14.8%) | 21/27 (77.8%); forum/social 2/27 (7.4%) |

Read it as, type by type, in this sample:

- **Mostly public sources on ChatGPT:** R2 definition, step-by-step, checklist and rules questions (rows above, all small), and R1 eligibility or process questions (46/48, 7 of the 10 from family law).
- **Mostly commercial on both engines:** R1 best-list (ChatGPT 120/148, AI Mode 46/73) and R1 price questions (ChatGPT 59/99, AI Mode 73/83). AI Mode leaned further to commercial pages than ChatGPT on price, not on best-list.
- **Mostly commercial on ChatGPT:** R2 near-me (28/30) and is-X-good (21/27), both small. AI Mode was not measured on these types.
- **Different from R1 price:** R2 "cost for my case" questions on ChatGPT went 15/23 to public sources (small).

## Findings · sources, stability and pages

### 4. Forums, video and social

- R1 ChatGPT: 0 of 307 citations. R2 ChatGPT: 3 of 241 (a parents' forum twice on a tuition "is X good" question, a document-sharing site once on a B2B statistic question). R2 second ask: 1 of 137.
- R1 AI Mode: 30 of 219 (13.7%): YouTube 13, Reddit 10, Facebook 4, LinkedIn 2, Medium 1. By industry, B2B SaaS 16 of 40 (40.0%), e-commerce 6 of 27 *(small)*.

### 5. The first-cited source

| Leg | Government + public | Commercial | Forum/social | Google cards |
|---|---|---|---|---|
| R1 ChatGPT (59 answers) | 21/59 (35.6%) | 38/59 (64.4%) | 0/59 (0.0%) | 0/59 (0.0%) |
| R1 AI Mode (55 answers) | 6/55 (10.9%) | 34/55 (61.8%) | 10/55 (18.2%) | 5/55 (9.1%) |
| R2 ChatGPT (47 answers) | 28/47 (59.6%) | 18/47 (38.3%) | 1/47 (2.1%) | 0/47 (0.0%) |

ChatGPT position is the order of first mention in the answer text; AI Mode position is the order of its source list.

### 6. The kind of source held steadier than the exact URL

30 R2 questions (dental, B2B SaaS, e-commerce) were asked to ChatGPT a second time, minutes later:

- 53 of 222 distinct URLs appeared in both asks (23.9%); 64 of 146 domains did (43.8%). Of the 29 questions that cited anything in either ask, 1 returned the identical URL set, and that was a 2-URL answer.
- The government + public share barely moved: 83/138 (60.1%) in the official run, 80/137 (58.4%) on the second ask.

So read the source mix, and re-ask any question more than once before judging it.

### 7. Sources that recur within an industry

Share of citations going to domains cited in two or more questions of the same industry:

| Leg | Dental | Family law | Tuition | B2B SaaS | E-commerce |
|---|---|---|---|---|---|
| R1 ChatGPT | 26/50 (52.0%); 4 of these 6 domains are government | 41/60 (68.3%); all 5 are government | 17/74 (23.0%); all 6 commercial | 22/55 (40.0%); all 7 commercial | 27/68 (39.7%) |
| R1 AI Mode | 15/52 (28.8%) | 32/52 (61.5%) | 23/48 (47.9%) | 15/40 (37.5%); all 3 are forum/social | 18/27 (66.7%) *(small)* |
| R2 ChatGPT | 14/43 (32.6%) | 45/59 (76.3%) | 22/44 (50.0%) | 32/61 (52.5%) | 0/34 (0.0%) |

Public bodies that recurred (questions citing them, out of that industry's answered questions on that leg: 12 R1 and 10 R2, except tuition with 11 R1 ChatGPT and 9 R2 ChatGPT):

- Dental: `moh.gov.sg` in 7 of 12 (R1 ChatGPT) and 5 of 10 (R2 ChatGPT); `singhealth.com.sg` in 5 of 12 (R1 ChatGPT); `sdc.gov.sg` in 2 of 12 (R1 ChatGPT); `cpf.gov.sg` in 3 of 10 (R2 ChatGPT); `fda.gov`, the US regulator, also in 3 of 10 (R2 ChatGPT).
- Family law: `judiciary.gov.sg` in 10 of 12 (R1 ChatGPT), 5 of 12 (R1 AI Mode) and 7 of 10 (R2 ChatGPT); `ask.gov.sg` in 5 of 12 (R1 ChatGPT); `agc.gov.sg` in 4 of 10 (R2 ChatGPT).
- Tuition: `moe.gov.sg` in 3 of 9 and `moe.edu.sg` in 2 of 9 (R2 ChatGPT); `seab.gov.sg` in 2 of 9 (R2 ChatGPT).
- B2B SaaS: `iras.gov.sg` in 5 of 10 and `cpf.gov.sg` in 3 of 10 (R2 ChatGPT); `mom.gov.sg` and `imda.gov.sg` in 2 of 10 each.
- E-commerce: `nea.gov.sg` in 3 of 12 (R1 ChatGPT).

Third-party directories and media that were cited (one night, one ask, so a pointer, not a list to rank): legal directories `doylesguide.com` and `chambers.com` (R1 ChatGPT, family law, 1 question each); `singaporelegaladvice.com` (cited by both engines in R1 family law); `channelnewsasia.com` (R1 ChatGPT, tuition, 2 questions); `hardwarezone.com.sg` (R1 AI Mode, e-commerce, 1 question). Business sites are not named here; `lookup.py` shows them as examples.

### 8. What the cited pages looked like (92 R1 page teardowns)

92 cited R1 pages were taken apart one by one (AI-assisted annotation; not a random sample; quote positions estimated by eye).

- **Owner:** a business's own site 63/92 (68.5%); third-party media or directory 16/92 (17.4%); government or public 13/92 (14.1%).
- **By engine:** pages only ChatGPT cited (35): business 20, third party 8, government or public 7. Pages only AI Mode cited (42): business 34 (81.0%), third party 7, government or public 1. Pages both cited (15): business 9, government or public 5, third party 1 *(small)*.
- **Which business pages:** of ChatGPT-only business pages, 14 of 20 were product, service or pricing detail pages *(small)*. Of AI Mode-only business pages, 20 of 34 were articles (guides and blog posts), 5 comparison pages, 4 best-lists.
- **Page features:** an HTML table on 47 of 89 pages (52.8%); an FAQ block on 44 of 81 (54.3%). The earliest quoted line sat in the top 30% of the page on 65 of 82 pages (79.3%), and in the top 10% on 41 of 82 (50.0%).

### 9. Dental page types (hand-labelled, dental and aesthetics only)

| Leg (citations) | Most-cited page types |
|---|---|
| R1 ChatGPT (50) | one question, one page 7; definition 7; price guide 6; single-service price 5; subsidy and limit rules 5 |
| R1 AI Mode (52) | price guide 16 (30.8%); single-service price 7; booking page 6; comparison 5; Google card 4 |
| R2 ChatGPT (43) | definition 9 (20.9%); one question, one page 6; manufacturer product page 4; device regulatory documents 4 |

Other industries have no per-citation page type; do not carry these shares over. The full catalogue has 46 page types (9 tier A, 33 tier B, 4 tier C); block orders for each are in the geo-playbook skill's `references/page-types.md`.

### 10. Chinese questions *(small)*

The Chinese questions are not spread like the English ones, so language cannot be read on its own here. R1: all 6 Chinese questions come from dental, family law and tuition (none from B2B SaaS or e-commerce, the two industries with the lowest government + public shares on both R1 legs). R2: all 5 are definition, rules or checklist questions, the types that went mostly to public sources in English too.

Share of citations to government + public, Chinese against English questions from the same industries (R1) or the same question types (R2):

- R1 ChatGPT: Chinese 18 of 33 (6 questions), English 85 of 151. No clear gap.
- R1 AI Mode: Chinese 9 of 31 (6 questions), English 18 of 121. A gap remains, on 6 questions.
- R2 ChatGPT: Chinese 21 of 22 (5 questions), English 47 of 57.

Against all English questions the gaps look larger (R1 ChatGPT 99 of 274, R1 AI Mode 18 of 188, R2 ChatGPT 138 of 219). Restricting English to the same industries or types shrinks every gap and closes the R1 ChatGPT one, so in this sample language cannot be separated from industry and question type.

## What to do

Each row starts from the source mix (measured) and gives the practice that follows (not measured). Every number in this table: AI Citations SG 2026, Singapore, 2026-09-23, API results, one ask per question; R1 = 60 questions on ChatGPT and Google AI Mode, R2 = 50 other questions on ChatGPT only.

| When the mix leans to… | On your own site | Get listed or corrected |
|---|---|---|
| **Government and public bodies** (R2 ChatGPT definition, step-by-step, checklist and rules questions, all small; R1 ChatGPT eligibility or process 46/48; R1 ChatGPT dental 38/50 and family law 48/60) | You will not replace the official page, so sit next to it. One page per question: the direct answer in the first lines, every fact matching the official source (name it, link it, date it), then what the official page lacks: your fee, your steps, what to bring, who to call. Definition and "one question, one page" types for dental. | Check that every official register, public directory or professional-body listing that names you is current. Correct errors through the body's own process. |
| **Commercial pages on price** (R1 AI Mode price 73/83; R1 ChatGPT price 59/99; R1 AI Mode dental price guides 16/52. Not R2 ChatGPT "cost for my case": 15/23 public, small) | A price guide page with an HTML table: real prices or ranges, what is included, the date, and a short "what changes the price" section. In regulated industries, write it within the price rules first. | Make sure third-party price roundups that list you show your current prices. |
| **Commercial pages on best-list, near-me and review questions** (R1 ChatGPT best-list 120/148; R2 ChatGPT near-me 28/30, 5 questions, small; R2 ChatGPT is-X-good 21/27, 6 questions, small) | A plain page per branch or service: name, address, nearest MRT, hours, services, prices, credentials, in visible HTML. | Third-party directories, rankings and media that cover your category (for example legal directories in family law). Ask for factual corrections, never for paid placement presented as editorial. |
| **Forum, video and social** (mostly R1 AI Mode in this sample: comparison 15/41, all of them on B2B SaaS and e-commerce questions; B2B SaaS overall 16/40) | A comparison page on your own site that answers the "X vs Y" question fairly. | Genuine presence on YouTube and Reddit: product demos, how-to videos, staff answers that disclose who they are. No fake reviews or planted posts. ChatGPT rarely cited these sites in this sample (R1 0/307, R2 3/241). |
| **Google cards** (R1 AI Mode: e-commerce 12/27 *(small)*; best-list 10/73) | — | The cards are Google's own pages, and the data does not show what feeds them. The practical step is to keep your Google Business Profile and product listings complete and accurate. |
| **Any cited page** (92 teardowns) | Put the answer in the first 30% of the page; put prices and specs in a real table; add an FAQ block for the follow-up questions. These are common features of cited pages, not guarantees. | — |

Then tell the user to check their own questions: re-ask them on both engines more than once, before and after the change, because one ask is a sample.

## Caveats (say the relevant ones every time)

- **Small samples.** 12 R1 and 10 R2 questions per industry; 5 to 8 questions per R2 type; 1 to 22 per R1 tag.
- **One ask per question.** Only 53 of 222 distinct URLs appeared in both asks when 30 questions were asked twice. These are source mixes, never rankings.
- **Failed calls.** 3 calls returned nothing (2 ChatGPT, 1 AI Mode, all tuition). They are not measured, not "no citations".
- **Engines.** AI Mode was measured in R1 only. All results are API results, not what a person sees in the consumer apps, and AI Mode went through a third-party API.
- **Scope.** Singapore only, five industries, mostly English, one night (2026-09-23).
- **Site types** are classified by domain rules and were not hand-checked. "Commercial" mixes businesses, media, directories and review sites.
- **Teardowns.** The 92 pages are not a random sample; owner labels come from the annotators' notes; quote positions were estimated by eye.
- **Google organic rankings** are not in the published files, so this skill says nothing about them.

## Reference files

| File | Load for |
|---|---|
| [references/findings.md](references/findings.md) | Every number in this file with its `stats.json` key, plus one card per industry |
| [references/stats.json](references/stats.json) | All computed numbers, including top domains per industry and leg, and the input file hashes |
| [scripts/stats.py](scripts/stats.py) | Recompute `stats.json` from the dataset |
| [scripts/lookup.py](scripts/lookup.py) | Step 4: the closest measured questions and what each engine cited |
| [scripts/check_numbers.py](scripts/check_numbers.py) | Confirm every n/N, n of N and count with a percentage in `SKILL.md` and `findings.md` matches `stats.json` |

## Cite and credit

Data: Pang, Haoyang (2026). *Singapore GEO Citation Probes, September 2026 (ChatGPT and Google AI Mode)* (Version 1.0) [Data set]. Canlah AI. Zenodo. https://doi.org/10.5281/zenodo.23005020 · https://canlah.ai/data/ai-citations-sg-2026/ · https://github.com/Canlah-AI/ai-citations-sg-2026 (CC BY 4.0). The pages behind the cited URLs belong to their owners.

Content © Canlah AI, CC BY 4.0. Scripts: MIT, © 2026 Canlah AI (see `scripts/LICENSE-CODE`). Attribute as: "Singapore AI Citation Sources by Canlah AI, data from AI Citations SG 2026 (DOI 10.5281/zenodo.23005020)".
