# Findings ledger · AI Citations SG 2026

Every number used in `SKILL.md`, with the `stats.json` key it comes from. `scripts/check_numbers.py` recomputes each row from `stats.json` and fails if a value does not match, or if an n/N, an n of N or a count with a percentage in `SKILL.md` or in the prose below is not in the ledger. Bare counts in the text (for example "YouTube 13") are not matched automatically; each has its own row here. `scripts/stats.py` rebuilds `stats.json` from the dataset.

Data: Pang, H. (2026). *Singapore GEO Citation Probes, September 2026 (ChatGPT and Google AI Mode)*, v1.0. Canlah AI. CC BY 4.0. https://doi.org/10.5281/zenodo.23005020 · https://canlah.ai/data/ai-citations-sg-2026/

Context for every row: Singapore; both rounds on 2026-09-23 (UTC+8); ChatGPT = OpenAI Responses API, `gpt-5.5` with web search, approximate location Singapore; Google AI Mode = third-party SERP API, `gl=sg`, round 1 only; one citation = one distinct URL in one answer, official runs only; 3 failed calls (R1-TUI-10 and R2-TUI-07 on ChatGPT, R1-TUI-03 on AI Mode) returned no answer and are left out of every denominator; R1 (60 questions) and R2 (50 different questions) are never added. *(small)* marks a denominator under 30 citations; subsets with fewer than 10 questions are also small even when the row carries no mark.

Key paths are separated by `/`. A part written `[field=value]` picks the list item whose `field` equals `value`.

## Industry cards

Use these as the first read for one industry. Each line is a separate cut; do not combine them.

**Dental and aesthetics** (12 R1, 10 R2 questions)
- ChatGPT R1: government + public 38/50; `moh.gov.sg` cited in 7 of 12 questions. ChatGPT R2: 30/43; `fda.gov` (US regulator) in 3 of 10.
- AI Mode R1: commercial 39/52; price guide pages 16/52; Google cards 4/52.
- Shared between engines, question by question: 6/96 URLs.

**Family law** (12 R1, 10 R2)
- ChatGPT R1: government + public 48/60; `judiciary.gov.sg` in 10 of 12 questions. ChatGPT R2: 50/59.
- AI Mode R1: government + public 15/52; commercial 36/52.
- Shared between engines: 6/106 URLs.

**Tuition** (12 R1, 10 R2; answered: 11 R1 ChatGPT, 11 R1 AI Mode, 9 R2 ChatGPT, because 3 calls failed)
- ChatGPT R1: commercial 57/74; government + public 17/74. ChatGPT R2: government + public 26/44 (`moe.gov.sg` in 3 of 9 answered questions).
- AI Mode R1: commercial 37/48; forum/social 5/48.
- Shared between engines: 6/116 URLs.

**B2B SaaS** (12 R1, 10 R2)
- ChatGPT R1: commercial 49/55. ChatGPT R2: government + public 34/61 (`iras.gov.sg` in 5 of 10).
- AI Mode R1: forum/social 16/40; commercial 24/40.
- Shared between engines: 1/94 URLs.

**E-commerce** (12 R1, 10 R2)
- ChatGPT R1: commercial 60/68. ChatGPT R2: government + public 19/34.
- AI Mode R1 (10 questions with citations): Google cards 12/27 *(small)*; forum/social 6/27 *(small)*.
- Shared between engines: 0/95 URLs.


## Ledger · Collection

| What | Value | `stats.json` key |
|---|---|---|
| ChatGPT model receipt gpt-5.5-2026-04-23, answered official calls | 108 | `collection/chatgpt_model_receipts_answered_official_calls/gpt-5.5-2026-04-23` |
| Receipt gpt-5.5-2026-04-23, of answered official ChatGPT calls | 108 of 108 | `collection/chatgpt_model_receipts_answered_official_calls/gpt-5.5-2026-04-23` ; `collection/official_calls/chatgpt/answered` |
| Official ChatGPT calls made | 110 | `collection/official_calls/chatgpt/made` |
| Official ChatGPT calls failed (R1-TUI-10 connection error, R2-TUI-07 read timeout) | 2 | `collection/official_calls/chatgpt/failed` |
| Official AI Mode calls made | 60 | `collection/official_calls/google_ai_mode/made` |
| Official AI Mode calls failed (R1-TUI-03 rate-limited) | 1 | `collection/official_calls/google_ai_mode/failed` |
| Questions, total | 110 | `collection/questions/total` |
| R1 questions | 60 | `collection/questions/by_round/r1` |
| R2 questions | 50 | `collection/questions/by_round/r2` |
| R1 questions in Chinese | 6 | `collection/questions/by_round_language/r1_zh` |
| R2 questions in Chinese | 5 | `collection/questions/by_round_language/r2_zh` |
| Questions per industry, R1 | 12 | `collection/questions/per_industry_per_round/r1` |
| Questions per industry, R2 | 10 | `collection/questions/per_industry_per_round/r2` |
| R1 ChatGPT citations | 307 | `overview/r1_chatgpt/citations` |
| R1 ChatGPT answered calls with citations | 59/59 (100.0%) | `overview/r1_chatgpt/answers_with_citations` |
| R1 AI Mode citations | 219 | `overview/r1_google_ai_mode/citations` |
| R1 AI Mode answered calls with citations | 55/59 (93.2%) | `overview/r1_google_ai_mode/answers_with_citations` |
| R2 ChatGPT citations | 241 | `overview/r2_chatgpt/citations` |
| R2 ChatGPT answered calls with citations | 47/49 (95.9%) | `overview/r2_chatgpt/answers_with_citations` |
| Tuition, R1 ChatGPT, answered questions | 11 | `overview/r1_chatgpt/answered_by_industry/tuition_education` |
| Tuition, R1 AI Mode, answered questions | 11 | `overview/r1_google_ai_mode/answered_by_industry/tuition_education` |
| Tuition, R2 ChatGPT, answered questions | 9 | `overview/r2_chatgpt/answered_by_industry/tuition_education` |
| Government-class citations on non-Singapore domains, three legs | 8 | `government_domains_outside_singapore/all_legs_citations` |
| E-commerce questions with AI Mode citations (of 12) | 10 of 12 | `site_type_mix_by_industry/r1_google_ai_mode/ecommerce/questions` ; `collection/questions/per_industry_per_round/r1` |

## Ledger · 1. Engine overlap (R1)

| What | Value | `stats.json` key |
|---|---|---|
| URLs shared, question by question | 19/507 (3.7%) | `engine_overlap_r1/all_industries/per_question_urls_shared` |
| Registered domains shared, question by question | 31/403 (7.7%) | `engine_overlap_r1/all_industries/per_question_reg_domains_shared` |
| Questions both engines answered with sources | 54 | `engine_overlap_r1/all_industries/questions_both_engines_cited` |
| Of those, questions sharing at least one URL | 18/54 (33.3%) | `engine_overlap_r1/all_industries/questions_sharing_at_least_one_url` |
| Domains cited by both engines, whole question set | 27/275 (9.8%) | `engine_overlap_r1/all_industries/set_level_reg_domains_cited_by_both` |
| Of those 27: commercial | 19 | `engine_overlap_r1/all_industries/site_types_of_domains_cited_by_both/commercial_media_other` |
| Of those 27: government | 7 | `engine_overlap_r1/all_industries/site_types_of_domains_cited_by_both/government` |
| Of those 27: public | 1 | `engine_overlap_r1/all_industries/site_types_of_domains_cited_by_both/public_nonprofit` |
| E-commerce URLs shared | 0/95 (0.0%) | `engine_overlap_r1/ecommerce/per_question_urls_shared` |
| E-commerce questions sharing a URL | 0/10 (0.0%) *(small)* | `engine_overlap_r1/ecommerce/questions_sharing_at_least_one_url` |
| B2B SaaS URLs shared | 1/94 (1.1%) | `engine_overlap_r1/b2b_saas/per_question_urls_shared` |
| B2B SaaS questions sharing a URL | 1/11 (9.1%) *(small)* | `engine_overlap_r1/b2b_saas/questions_sharing_at_least_one_url` |

## Ledger · 2. Industry mix (Table A)

| What | Value | `stats.json` key |
|---|---|---|
| Dental and aesthetics, R1 ChatGPT, government + public | 38/50 (76.0%) | `site_type_mix_by_industry/r1_chatgpt/dental_aesthetics/mix/government_plus_public_nonprofit` |
| Dental and aesthetics, R1 AI Mode, government + public | 7/52 (13.5%) | `site_type_mix_by_industry/r1_google_ai_mode/dental_aesthetics/mix/government_plus_public_nonprofit` |
| Dental and aesthetics, R1 AI Mode, commercial | 39/52 (75.0%) | `site_type_mix_by_industry/r1_google_ai_mode/dental_aesthetics/mix/commercial_media_other` |
| Dental and aesthetics, R1 AI Mode, forum/social | 2/52 (3.8%) | `site_type_mix_by_industry/r1_google_ai_mode/dental_aesthetics/mix/ugc_social` |
| Dental and aesthetics, R1 AI Mode, Google cards | 4/52 (7.7%) | `site_type_mix_by_industry/r1_google_ai_mode/dental_aesthetics/mix/google_internal` |
| Dental and aesthetics, R2 ChatGPT, government + public | 30/43 (69.8%) | `site_type_mix_by_industry/r2_chatgpt/dental_aesthetics/mix/government_plus_public_nonprofit` |
| Family law, R1 ChatGPT, government + public | 48/60 (80.0%) | `site_type_mix_by_industry/r1_chatgpt/family_law/mix/government_plus_public_nonprofit` |
| Family law, R1 AI Mode, government + public | 15/52 (28.8%) | `site_type_mix_by_industry/r1_google_ai_mode/family_law/mix/government_plus_public_nonprofit` |
| Family law, R1 AI Mode, commercial | 36/52 (69.2%) | `site_type_mix_by_industry/r1_google_ai_mode/family_law/mix/commercial_media_other` |
| Family law, R1 AI Mode, forum/social | 1/52 (1.9%) | `site_type_mix_by_industry/r1_google_ai_mode/family_law/mix/ugc_social` |
| Family law, R1 AI Mode, Google cards | 0/52 (0.0%) | `site_type_mix_by_industry/r1_google_ai_mode/family_law/mix/google_internal` |
| Family law, R2 ChatGPT, government + public | 50/59 (84.7%) | `site_type_mix_by_industry/r2_chatgpt/family_law/mix/government_plus_public_nonprofit` |
| Tuition, R1 ChatGPT, government + public | 17/74 (23.0%) | `site_type_mix_by_industry/r1_chatgpt/tuition_education/mix/government_plus_public_nonprofit` |
| Tuition, R1 AI Mode, government + public | 5/48 (10.4%) | `site_type_mix_by_industry/r1_google_ai_mode/tuition_education/mix/government_plus_public_nonprofit` |
| Tuition, R1 AI Mode, commercial | 37/48 (77.1%) | `site_type_mix_by_industry/r1_google_ai_mode/tuition_education/mix/commercial_media_other` |
| Tuition, R1 AI Mode, forum/social | 5/48 (10.4%) | `site_type_mix_by_industry/r1_google_ai_mode/tuition_education/mix/ugc_social` |
| Tuition, R1 AI Mode, Google cards | 1/48 (2.1%) | `site_type_mix_by_industry/r1_google_ai_mode/tuition_education/mix/google_internal` |
| Tuition, R2 ChatGPT, government + public | 26/44 (59.1%) | `site_type_mix_by_industry/r2_chatgpt/tuition_education/mix/government_plus_public_nonprofit` |
| B2B SaaS, R1 ChatGPT, government + public | 6/55 (10.9%) | `site_type_mix_by_industry/r1_chatgpt/b2b_saas/mix/government_plus_public_nonprofit` |
| B2B SaaS, R1 AI Mode, government + public | 0/40 (0.0%) | `site_type_mix_by_industry/r1_google_ai_mode/b2b_saas/mix/government_plus_public_nonprofit` |
| B2B SaaS, R1 AI Mode, commercial | 24/40 (60.0%) | `site_type_mix_by_industry/r1_google_ai_mode/b2b_saas/mix/commercial_media_other` |
| B2B SaaS, R1 AI Mode, forum/social | 16/40 (40.0%) | `site_type_mix_by_industry/r1_google_ai_mode/b2b_saas/mix/ugc_social` |
| B2B SaaS, R1 AI Mode, Google cards | 0/40 (0.0%) | `site_type_mix_by_industry/r1_google_ai_mode/b2b_saas/mix/google_internal` |
| B2B SaaS, R2 ChatGPT, government + public | 34/61 (55.7%) | `site_type_mix_by_industry/r2_chatgpt/b2b_saas/mix/government_plus_public_nonprofit` |
| E-commerce, R1 ChatGPT, government + public | 8/68 (11.8%) | `site_type_mix_by_industry/r1_chatgpt/ecommerce/mix/government_plus_public_nonprofit` |
| E-commerce, R1 AI Mode, government + public | 0/27 (0.0%) *(small)* | `site_type_mix_by_industry/r1_google_ai_mode/ecommerce/mix/government_plus_public_nonprofit` |
| E-commerce, R1 AI Mode, commercial | 9/27 (33.3%) *(small)* | `site_type_mix_by_industry/r1_google_ai_mode/ecommerce/mix/commercial_media_other` |
| E-commerce, R1 AI Mode, forum/social | 6/27 (22.2%) *(small)* | `site_type_mix_by_industry/r1_google_ai_mode/ecommerce/mix/ugc_social` |
| E-commerce, R1 AI Mode, Google cards | 12/27 (44.4%) *(small)* | `site_type_mix_by_industry/r1_google_ai_mode/ecommerce/mix/google_internal` |
| E-commerce, R2 ChatGPT, government + public | 19/34 (55.9%) | `site_type_mix_by_industry/r2_chatgpt/ecommerce/mix/government_plus_public_nonprofit` |
| All five, R1 ChatGPT, government + public | 117/307 (38.1%) | `site_type_mix_by_industry/r1_chatgpt/all_industries/mix/government_plus_public_nonprofit` |
| All five, R1 AI Mode, government + public | 27/219 (12.3%) | `site_type_mix_by_industry/r1_google_ai_mode/all_industries/mix/government_plus_public_nonprofit` |
| All five, R1 AI Mode, commercial | 145/219 (66.2%) | `site_type_mix_by_industry/r1_google_ai_mode/all_industries/mix/commercial_media_other` |
| All five, R1 AI Mode, forum/social | 30/219 (13.7%) | `site_type_mix_by_industry/r1_google_ai_mode/all_industries/mix/ugc_social` |
| All five, R1 AI Mode, Google cards | 17/219 (7.8%) | `site_type_mix_by_industry/r1_google_ai_mode/all_industries/mix/google_internal` |
| All five, R2 ChatGPT, government + public | 159/241 (66.0%) | `site_type_mix_by_industry/r2_chatgpt/all_industries/mix/government_plus_public_nonprofit` |
| Family law, R1 ChatGPT, government alone | 46/60 (76.7%) | `site_type_mix_by_industry/r1_chatgpt/family_law/mix/government` |
| R1 ChatGPT, forum/social, all five | 0/307 (0.0%) | `site_type_mix_by_industry/r1_chatgpt/all_industries/mix/ugc_social` |
| R1 ChatGPT, Google cards, all five | 0/307 (0.0%) | `site_type_mix_by_industry/r1_chatgpt/all_industries/mix/google_internal` |

## Ledger · 3a. Question type, R1 (Table B)

| What | Value | `stats.json` key |
|---|---|---|
| R1 price: questions | 22 | `site_type_mix_by_question_type/r1/price/questions` |
| R1 price, chatgpt, government_plus_public_nonprofit | 40/99 (40.4%) | `site_type_mix_by_question_type/r1/price/chatgpt/mix/government_plus_public_nonprofit` |
| R1 price, chatgpt, commercial_media_other | 59/99 (59.6%) | `site_type_mix_by_question_type/r1/price/chatgpt/mix/commercial_media_other` |
| R1 price, chatgpt, ugc_social | 0/99 (0.0%) | `site_type_mix_by_question_type/r1/price/chatgpt/mix/ugc_social` |
| R1 price, chatgpt, google_internal | 0/99 (0.0%) | `site_type_mix_by_question_type/r1/price/chatgpt/mix/google_internal` |
| R1 price, google_ai_mode, government_plus_public_nonprofit | 6/83 (7.2%) | `site_type_mix_by_question_type/r1/price/google_ai_mode/mix/government_plus_public_nonprofit` |
| R1 price, google_ai_mode, commercial_media_other | 73/83 (88.0%) | `site_type_mix_by_question_type/r1/price/google_ai_mode/mix/commercial_media_other` |
| R1 price, google_ai_mode, ugc_social | 2/83 (2.4%) | `site_type_mix_by_question_type/r1/price/google_ai_mode/mix/ugc_social` |
| R1 price, google_ai_mode, google_internal | 2/83 (2.4%) | `site_type_mix_by_question_type/r1/price/google_ai_mode/mix/google_internal` |
| R1 best_list: questions | 22 | `site_type_mix_by_question_type/r1/best_list/questions` |
| R1 best_list, chatgpt, government_plus_public_nonprofit | 28/148 (18.9%) | `site_type_mix_by_question_type/r1/best_list/chatgpt/mix/government_plus_public_nonprofit` |
| R1 best_list, chatgpt, commercial_media_other | 120/148 (81.1%) | `site_type_mix_by_question_type/r1/best_list/chatgpt/mix/commercial_media_other` |
| R1 best_list, chatgpt, ugc_social | 0/148 (0.0%) | `site_type_mix_by_question_type/r1/best_list/chatgpt/mix/ugc_social` |
| R1 best_list, chatgpt, google_internal | 0/148 (0.0%) | `site_type_mix_by_question_type/r1/best_list/chatgpt/mix/google_internal` |
| R1 best_list, google_ai_mode, government_plus_public_nonprofit | 6/73 (8.2%) | `site_type_mix_by_question_type/r1/best_list/google_ai_mode/mix/government_plus_public_nonprofit` |
| R1 best_list, google_ai_mode, commercial_media_other | 46/73 (63.0%) | `site_type_mix_by_question_type/r1/best_list/google_ai_mode/mix/commercial_media_other` |
| R1 best_list, google_ai_mode, ugc_social | 11/73 (15.1%) | `site_type_mix_by_question_type/r1/best_list/google_ai_mode/mix/ugc_social` |
| R1 best_list, google_ai_mode, google_internal | 10/73 (13.7%) | `site_type_mix_by_question_type/r1/best_list/google_ai_mode/mix/google_internal` |
| R1 comparison: questions | 12 | `site_type_mix_by_question_type/r1/comparison/questions` |
| R1 comparison, chatgpt, government_plus_public_nonprofit | 16/52 (30.8%) | `site_type_mix_by_question_type/r1/comparison/chatgpt/mix/government_plus_public_nonprofit` |
| R1 comparison, chatgpt, commercial_media_other | 36/52 (69.2%) | `site_type_mix_by_question_type/r1/comparison/chatgpt/mix/commercial_media_other` |
| R1 comparison, chatgpt, ugc_social | 0/52 (0.0%) | `site_type_mix_by_question_type/r1/comparison/chatgpt/mix/ugc_social` |
| R1 comparison, chatgpt, google_internal | 0/52 (0.0%) | `site_type_mix_by_question_type/r1/comparison/chatgpt/mix/google_internal` |
| R1 comparison, google_ai_mode, government_plus_public_nonprofit | 1/41 (2.4%) | `site_type_mix_by_question_type/r1/comparison/google_ai_mode/mix/government_plus_public_nonprofit` |
| R1 comparison, google_ai_mode, commercial_media_other | 23/41 (56.1%) | `site_type_mix_by_question_type/r1/comparison/google_ai_mode/mix/commercial_media_other` |
| R1 comparison, google_ai_mode, ugc_social | 15/41 (36.6%) | `site_type_mix_by_question_type/r1/comparison/google_ai_mode/mix/ugc_social` |
| R1 comparison, google_ai_mode, google_internal | 2/41 (4.9%) | `site_type_mix_by_question_type/r1/comparison/google_ai_mode/mix/google_internal` |
| R1 eligibility_or_process: questions | 10 | `site_type_mix_by_question_type/r1/eligibility_or_process/questions` |
| R1 eligibility_or_process, chatgpt, government_plus_public_nonprofit | 46/48 (95.8%) | `site_type_mix_by_question_type/r1/eligibility_or_process/chatgpt/mix/government_plus_public_nonprofit` |
| R1 eligibility_or_process, chatgpt, commercial_media_other | 2/48 (4.2%) | `site_type_mix_by_question_type/r1/eligibility_or_process/chatgpt/mix/commercial_media_other` |
| R1 eligibility_or_process, chatgpt, ugc_social | 0/48 (0.0%) | `site_type_mix_by_question_type/r1/eligibility_or_process/chatgpt/mix/ugc_social` |
| R1 eligibility_or_process, chatgpt, google_internal | 0/48 (0.0%) | `site_type_mix_by_question_type/r1/eligibility_or_process/chatgpt/mix/google_internal` |
| R1 eligibility_or_process, google_ai_mode, government_plus_public_nonprofit | 20/46 (43.5%) | `site_type_mix_by_question_type/r1/eligibility_or_process/google_ai_mode/mix/government_plus_public_nonprofit` |
| R1 eligibility_or_process, google_ai_mode, commercial_media_other | 23/46 (50.0%) | `site_type_mix_by_question_type/r1/eligibility_or_process/google_ai_mode/mix/commercial_media_other` |
| R1 eligibility_or_process, google_ai_mode, ugc_social | 1/46 (2.2%) | `site_type_mix_by_question_type/r1/eligibility_or_process/google_ai_mode/mix/ugc_social` |
| R1 eligibility_or_process, google_ai_mode, google_internal | 2/46 (4.3%) | `site_type_mix_by_question_type/r1/eligibility_or_process/google_ai_mode/mix/google_internal` |

## Ledger · 3a (continued). R1 question types: answered questions, industries, small tags

| What | Value | `stats.json` key |
|---|---|---|
| R1 best_list, AI Mode answered questions | 21 | `site_type_mix_by_question_type/r1/best_list/google_ai_mode/answered_questions` |
| R1 comparison: B2B SaaS questions | 5 | `site_type_mix_by_question_type/r1/comparison/industries/b2b_saas` |
| R1 comparison: dental questions | 4 | `site_type_mix_by_question_type/r1/comparison/industries/dental_aesthetics` |
| R1 comparison: tuition questions | 1 | `site_type_mix_by_question_type/r1/comparison/industries/tuition_education` |
| R1 comparison, AI Mode forum/social, B2B SaaS questions | 10 | `site_type_mix_by_question_type/r1/comparison/google_ai_mode/ugc_social_by_industry/b2b_saas` |
| R1 comparison, AI Mode forum/social, e-commerce questions | 5 | `site_type_mix_by_question_type/r1/comparison/google_ai_mode/ugc_social_by_industry/ecommerce` |
| R1 comparison, AI Mode forum/social, dental questions | 0 | `site_type_mix_by_question_type/r1/comparison/google_ai_mode/ugc_social_by_industry/dental_aesthetics` |
| R1 comparison, AI Mode citations, tuition questions | 0 | `site_type_mix_by_question_type/r1/comparison/google_ai_mode/citations_by_industry/tuition_education` |
| R1 best_list: tuition questions | 8 | `site_type_mix_by_question_type/r1/best_list/industries/tuition_education` |
| R1 best_list: e-commerce questions | 8 | `site_type_mix_by_question_type/r1/best_list/industries/ecommerce` |
| R1 eligibility_or_process: family law questions | 7 | `site_type_mix_by_question_type/r1/eligibility_or_process/industries/family_law` |
| R1 is_it_worth_it: questions | 3 | `site_type_mix_by_question_type/r1/is_it_worth_it/questions` |
| R1 remedy: questions | 2 | `site_type_mix_by_question_type/r1/remedy/questions` |
| R1 where_to_buy: questions | 2 | `site_type_mix_by_question_type/r1/where_to_buy/questions` |
| R1 how_to_choose: questions | 1 | `site_type_mix_by_question_type/r1/how_to_choose/questions` |

## Ledger · 3b. Question type, R2 ChatGPT (Table B)

| What | Value | `stats.json` key |
|---|---|---|
| R2 definition: questions in type | 6 | `site_type_mix_by_question_type/r2_chatgpt/definition/questions_in_family` |
| R2 definition: questions answered | 6 | `site_type_mix_by_question_type/r2_chatgpt/definition/questions_answered` |
| R2 definition: questions with citations | 5 | `site_type_mix_by_question_type/r2_chatgpt/definition/questions` |
| R2 definition, government + public | 17/18 (94.4%) *(small)* | `site_type_mix_by_question_type/r2_chatgpt/definition/mix/government_plus_public_nonprofit` |
| R2 definition, commercial | 1/18 (5.6%) *(small)* | `site_type_mix_by_question_type/r2_chatgpt/definition/mix/commercial_media_other` |
| R2 step_by_step: questions in type | 5 | `site_type_mix_by_question_type/r2_chatgpt/step_by_step/questions_in_family` |
| R2 step_by_step: questions answered | 5 | `site_type_mix_by_question_type/r2_chatgpt/step_by_step/questions_answered` |
| R2 step_by_step: questions with citations | 5 | `site_type_mix_by_question_type/r2_chatgpt/step_by_step/questions` |
| R2 step_by_step, government + public | 34/36 (94.4%) | `site_type_mix_by_question_type/r2_chatgpt/step_by_step/mix/government_plus_public_nonprofit` |
| R2 step_by_step, commercial | 2/36 (5.6%) | `site_type_mix_by_question_type/r2_chatgpt/step_by_step/mix/commercial_media_other` |
| R2 checklist: questions in type | 5 | `site_type_mix_by_question_type/r2_chatgpt/checklist/questions_in_family` |
| R2 checklist: questions answered | 5 | `site_type_mix_by_question_type/r2_chatgpt/checklist/questions_answered` |
| R2 checklist: questions with citations | 4 | `site_type_mix_by_question_type/r2_chatgpt/checklist/questions` |
| R2 checklist, government + public | 20/21 (95.2%) *(small)* | `site_type_mix_by_question_type/r2_chatgpt/checklist/mix/government_plus_public_nonprofit` |
| R2 checklist, commercial | 1/21 (4.8%) *(small)* | `site_type_mix_by_question_type/r2_chatgpt/checklist/mix/commercial_media_other` |
| R2 complete_guide: questions in type | 5 | `site_type_mix_by_question_type/r2_chatgpt/complete_guide/questions_in_family` |
| R2 complete_guide: questions answered | 4 | `site_type_mix_by_question_type/r2_chatgpt/complete_guide/questions_answered` |
| R2 complete_guide: questions with citations | 4 | `site_type_mix_by_question_type/r2_chatgpt/complete_guide/questions` |
| R2 complete_guide, government + public | 29/35 (82.9%) | `site_type_mix_by_question_type/r2_chatgpt/complete_guide/mix/government_plus_public_nonprofit` |
| R2 complete_guide, commercial | 6/35 (17.1%) | `site_type_mix_by_question_type/r2_chatgpt/complete_guide/mix/commercial_media_other` |
| R2 rules_and_legality: questions in type | 8 | `site_type_mix_by_question_type/r2_chatgpt/rules_and_legality/questions_in_family` |
| R2 rules_and_legality: questions answered | 8 | `site_type_mix_by_question_type/r2_chatgpt/rules_and_legality/questions_answered` |
| R2 rules_and_legality: questions with citations | 8 | `site_type_mix_by_question_type/r2_chatgpt/rules_and_legality/questions` |
| R2 rules_and_legality, government + public | 31/40 (77.5%) | `site_type_mix_by_question_type/r2_chatgpt/rules_and_legality/mix/government_plus_public_nonprofit` |
| R2 rules_and_legality, commercial | 9/40 (22.5%) | `site_type_mix_by_question_type/r2_chatgpt/rules_and_legality/mix/commercial_media_other` |
| R2 cost_for_my_case: questions in type | 5 | `site_type_mix_by_question_type/r2_chatgpt/cost_for_my_case/questions_in_family` |
| R2 cost_for_my_case: questions answered | 5 | `site_type_mix_by_question_type/r2_chatgpt/cost_for_my_case/questions_answered` |
| R2 cost_for_my_case: questions with citations | 5 | `site_type_mix_by_question_type/r2_chatgpt/cost_for_my_case/questions` |
| R2 cost_for_my_case, government + public | 15/23 (65.2%) *(small)* | `site_type_mix_by_question_type/r2_chatgpt/cost_for_my_case/mix/government_plus_public_nonprofit` |
| R2 cost_for_my_case, commercial | 8/23 (34.8%) *(small)* | `site_type_mix_by_question_type/r2_chatgpt/cost_for_my_case/mix/commercial_media_other` |
| R2 statistic: questions in type | 5 | `site_type_mix_by_question_type/r2_chatgpt/statistic/questions_in_family` |
| R2 statistic: questions answered | 5 | `site_type_mix_by_question_type/r2_chatgpt/statistic/questions_answered` |
| R2 statistic: questions with citations | 5 | `site_type_mix_by_question_type/r2_chatgpt/statistic/questions` |
| R2 statistic, government + public | 7/11 (63.6%) *(small)* | `site_type_mix_by_question_type/r2_chatgpt/statistic/mix/government_plus_public_nonprofit` |
| R2 statistic, commercial | 3/11 (27.3%) *(small)* | `site_type_mix_by_question_type/r2_chatgpt/statistic/mix/commercial_media_other` |
| R2 near_me: questions in type | 5 | `site_type_mix_by_question_type/r2_chatgpt/near_me/questions_in_family` |
| R2 near_me: questions answered | 5 | `site_type_mix_by_question_type/r2_chatgpt/near_me/questions_answered` |
| R2 near_me: questions with citations | 5 | `site_type_mix_by_question_type/r2_chatgpt/near_me/questions` |
| R2 near_me, government + public | 2/30 (6.7%) | `site_type_mix_by_question_type/r2_chatgpt/near_me/mix/government_plus_public_nonprofit` |
| R2 near_me, commercial | 28/30 (93.3%) | `site_type_mix_by_question_type/r2_chatgpt/near_me/mix/commercial_media_other` |
| R2 is_x_good_review: questions in type | 6 | `site_type_mix_by_question_type/r2_chatgpt/is_x_good_review/questions_in_family` |
| R2 is_x_good_review: questions answered | 6 | `site_type_mix_by_question_type/r2_chatgpt/is_x_good_review/questions_answered` |
| R2 is_x_good_review: questions with citations | 6 | `site_type_mix_by_question_type/r2_chatgpt/is_x_good_review/questions` |
| R2 is_x_good_review, government + public | 4/27 (14.8%) *(small)* | `site_type_mix_by_question_type/r2_chatgpt/is_x_good_review/mix/government_plus_public_nonprofit` |
| R2 is_x_good_review, commercial | 21/27 (77.8%) *(small)* | `site_type_mix_by_question_type/r2_chatgpt/is_x_good_review/mix/commercial_media_other` |
| R2 is_x_good_review, forum/social | 2/27 (7.4%) *(small)* | `site_type_mix_by_question_type/r2_chatgpt/is_x_good_review/mix/ugc_social` |
| R2 all types, government + public | 159/241 (66.0%) | `site_type_mix_by_industry/r2_chatgpt/all_industries/mix/government_plus_public_nonprofit` |

## Ledger · 4. Forums, video and social

| What | Value | `stats.json` key |
|---|---|---|
| R1 ChatGPT | 0/307 (0.0%) | `forum_and_social/r1_chatgpt/share` |
| R2 ChatGPT | 3/241 (1.2%) | `forum_and_social/r2_chatgpt/share` |
| R2 ChatGPT, kiasuparents.com (tuition) | 2 | `forum_and_social/r2_chatgpt/by_reg_domain/kiasuparents.com` |
| R2 ChatGPT, scribd.com (B2B) | 1 | `forum_and_social/r2_chatgpt/by_reg_domain/scribd.com` |
| R2 second ask (supplementary run) | 1 of 137 | `forum_and_social/r2_rerun_supplementary/citations` ; `forum_and_social/r2_rerun_supplementary/of` |
| R1 AI Mode | 30/219 (13.7%) | `forum_and_social/r1_google_ai_mode/share` |
| R1 AI Mode, youtube.com | 13 | `forum_and_social/r1_google_ai_mode/by_reg_domain/youtube.com` |
| R1 AI Mode, reddit.com | 10 | `forum_and_social/r1_google_ai_mode/by_reg_domain/reddit.com` |
| R1 AI Mode, facebook.com | 4 | `forum_and_social/r1_google_ai_mode/by_reg_domain/facebook.com` |
| R1 AI Mode, linkedin.com | 2 | `forum_and_social/r1_google_ai_mode/by_reg_domain/linkedin.com` |
| R1 AI Mode, medium.com | 1 | `forum_and_social/r1_google_ai_mode/by_reg_domain/medium.com` |
| R1 AI Mode, B2B SaaS | 16/40 (40.0%) | `site_type_mix_by_industry/r1_google_ai_mode/b2b_saas/mix/ugc_social` |
| R1 AI Mode, e-commerce | 6/27 (22.2%) *(small)* | `site_type_mix_by_industry/r1_google_ai_mode/ecommerce/mix/ugc_social` |

## Ledger · 5. First-cited source

| What | Value | `stats.json` key |
|---|---|---|
| r1_chatgpt, position 1, government_plus_public_nonprofit | 21/59 (35.6%) | `first_citation_site_type/r1_chatgpt/mix/government_plus_public_nonprofit` |
| r1_chatgpt, position 1, commercial_media_other | 38/59 (64.4%) | `first_citation_site_type/r1_chatgpt/mix/commercial_media_other` |
| r1_chatgpt, position 1, ugc_social | 0/59 (0.0%) | `first_citation_site_type/r1_chatgpt/mix/ugc_social` |
| r1_chatgpt, position 1, google_internal | 0/59 (0.0%) | `first_citation_site_type/r1_chatgpt/mix/google_internal` |
| r1_google_ai_mode, position 1, government_plus_public_nonprofit | 6/55 (10.9%) | `first_citation_site_type/r1_google_ai_mode/mix/government_plus_public_nonprofit` |
| r1_google_ai_mode, position 1, commercial_media_other | 34/55 (61.8%) | `first_citation_site_type/r1_google_ai_mode/mix/commercial_media_other` |
| r1_google_ai_mode, position 1, ugc_social | 10/55 (18.2%) | `first_citation_site_type/r1_google_ai_mode/mix/ugc_social` |
| r1_google_ai_mode, position 1, google_internal | 5/55 (9.1%) | `first_citation_site_type/r1_google_ai_mode/mix/google_internal` |
| r2_chatgpt, position 1, government_plus_public_nonprofit | 28/47 (59.6%) | `first_citation_site_type/r2_chatgpt/mix/government_plus_public_nonprofit` |
| r2_chatgpt, position 1, commercial_media_other | 18/47 (38.3%) | `first_citation_site_type/r2_chatgpt/mix/commercial_media_other` |
| r2_chatgpt, position 1, ugc_social | 1/47 (2.1%) | `first_citation_site_type/r2_chatgpt/mix/ugc_social` |
| r2_chatgpt, position 1, google_internal | 0/47 (0.0%) | `first_citation_site_type/r2_chatgpt/mix/google_internal` |

## Ledger · 6. Repeat-ask stability (R2)

| What | Value | `stats.json` key |
|---|---|---|
| Questions asked twice | 30 | `repeat_ask_stability_r2/questions` |
| Distinct URLs in both asks, of distinct URLs in either | 53/222 (23.9%) | `repeat_ask_stability_r2/urls_repeated` |
| Domains in both asks, of domains in either | 64/146 (43.8%) | `repeat_ask_stability_r2/reg_domains_repeated` |
| Questions with citations in either ask | 29 | `repeat_ask_stability_r2/questions_with_citations_in_either_ask` |
| Of those, questions with an identical URL set | 1/29 (3.4%) *(small)* | `repeat_ask_stability_r2/questions_with_identical_url_set` |
| Size of that identical URL set | 2 | `repeat_ask_stability_r2/identical_url_set_sizes/0` |
| Government + public, official run | 83/138 (60.1%) | `repeat_ask_stability_r2/site_type_mix_official_run/mix/government_plus_public_nonprofit` |
| Government + public, second ask | 80/137 (58.4%) | `repeat_ask_stability_r2/site_type_mix_second_ask/mix/government_plus_public_nonprofit` |

## Ledger · 7a. Recurring domains

| What | Value | `stats.json` key |
|---|---|---|
| r1_chatgpt, dental_aesthetics, citations to domains in 2+ questions | 26/50 (52.0%) | `recurring_domains_within_industry/legs/r1_chatgpt/dental_aesthetics/citations_going_to_those_domains` |
| r1_chatgpt, family_law, citations to domains in 2+ questions | 41/60 (68.3%) | `recurring_domains_within_industry/legs/r1_chatgpt/family_law/citations_going_to_those_domains` |
| r1_chatgpt, tuition_education, citations to domains in 2+ questions | 17/74 (23.0%) | `recurring_domains_within_industry/legs/r1_chatgpt/tuition_education/citations_going_to_those_domains` |
| r1_chatgpt, b2b_saas, citations to domains in 2+ questions | 22/55 (40.0%) | `recurring_domains_within_industry/legs/r1_chatgpt/b2b_saas/citations_going_to_those_domains` |
| r1_chatgpt, ecommerce, citations to domains in 2+ questions | 27/68 (39.7%) | `recurring_domains_within_industry/legs/r1_chatgpt/ecommerce/citations_going_to_those_domains` |
| r1_google_ai_mode, dental_aesthetics, citations to domains in 2+ questions | 15/52 (28.8%) | `recurring_domains_within_industry/legs/r1_google_ai_mode/dental_aesthetics/citations_going_to_those_domains` |
| r1_google_ai_mode, family_law, citations to domains in 2+ questions | 32/52 (61.5%) | `recurring_domains_within_industry/legs/r1_google_ai_mode/family_law/citations_going_to_those_domains` |
| r1_google_ai_mode, tuition_education, citations to domains in 2+ questions | 23/48 (47.9%) | `recurring_domains_within_industry/legs/r1_google_ai_mode/tuition_education/citations_going_to_those_domains` |
| r1_google_ai_mode, b2b_saas, citations to domains in 2+ questions | 15/40 (37.5%) | `recurring_domains_within_industry/legs/r1_google_ai_mode/b2b_saas/citations_going_to_those_domains` |
| r1_google_ai_mode, ecommerce, citations to domains in 2+ questions | 18/27 (66.7%) *(small)* | `recurring_domains_within_industry/legs/r1_google_ai_mode/ecommerce/citations_going_to_those_domains` |
| r2_chatgpt, dental_aesthetics, citations to domains in 2+ questions | 14/43 (32.6%) | `recurring_domains_within_industry/legs/r2_chatgpt/dental_aesthetics/citations_going_to_those_domains` |
| r2_chatgpt, family_law, citations to domains in 2+ questions | 45/59 (76.3%) | `recurring_domains_within_industry/legs/r2_chatgpt/family_law/citations_going_to_those_domains` |
| r2_chatgpt, tuition_education, citations to domains in 2+ questions | 22/44 (50.0%) | `recurring_domains_within_industry/legs/r2_chatgpt/tuition_education/citations_going_to_those_domains` |
| r2_chatgpt, b2b_saas, citations to domains in 2+ questions | 32/61 (52.5%) | `recurring_domains_within_industry/legs/r2_chatgpt/b2b_saas/citations_going_to_those_domains` |
| r2_chatgpt, ecommerce, citations to domains in 2+ questions | 0/34 (0.0%) | `recurring_domains_within_industry/legs/r2_chatgpt/ecommerce/citations_going_to_those_domains` |
| r1_chatgpt dental: domains in 2+ questions | 6 | `recurring_domains_within_industry/legs/r1_chatgpt/dental_aesthetics/domains_cited_in_2plus_questions` |
| r1_chatgpt dental: of those, government | 4 | `recurring_domains_within_industry/legs/r1_chatgpt/dental_aesthetics/site_types_of_those_domains/government` |
| r1_chatgpt family law: domains in 2+ questions (all government) | 5 | `recurring_domains_within_industry/legs/r1_chatgpt/family_law/site_types_of_those_domains/government` |
| r1_chatgpt tuition: domains in 2+ questions (all commercial) | 6 | `recurring_domains_within_industry/legs/r1_chatgpt/tuition_education/site_types_of_those_domains/commercial_media_other` |
| r1_chatgpt B2B: domains in 2+ questions (all commercial) | 7 | `recurring_domains_within_industry/legs/r1_chatgpt/b2b_saas/site_types_of_those_domains/commercial_media_other` |
| r1_google_ai_mode B2B: domains in 2+ questions (all forum/social) | 3 | `recurring_domains_within_industry/legs/r1_google_ai_mode/b2b_saas/site_types_of_those_domains/ugc_social` |

## Ledger · 7b. Named public bodies, directories and media

| What | Value | `stats.json` key |
|---|---|---|
| r1_chatgpt, dental_aesthetics: moh.gov.sg, questions citing it, of the industry's questions | 7 of 12 | `top_reg_domains_by_industry/legs/r1_chatgpt/dental_aesthetics/[reg_domain=moh.gov.sg]/questions_citing` ; `collection/questions/per_industry_per_round/r1` |
| r2_chatgpt, dental_aesthetics: moh.gov.sg, questions citing it, of the industry's questions | 5 of 10 | `top_reg_domains_by_industry/legs/r2_chatgpt/dental_aesthetics/[reg_domain=moh.gov.sg]/questions_citing` ; `collection/questions/per_industry_per_round/r2` |
| r1_chatgpt, dental_aesthetics: singhealth.com.sg, questions citing it, of the industry's questions | 5 of 12 | `top_reg_domains_by_industry/legs/r1_chatgpt/dental_aesthetics/[reg_domain=singhealth.com.sg]/questions_citing` ; `collection/questions/per_industry_per_round/r1` |
| r1_chatgpt, dental_aesthetics: sdc.gov.sg, questions citing it, of the industry's questions | 2 of 12 | `top_reg_domains_by_industry/legs/r1_chatgpt/dental_aesthetics/[reg_domain=sdc.gov.sg]/questions_citing` ; `collection/questions/per_industry_per_round/r1` |
| r2_chatgpt, dental_aesthetics: cpf.gov.sg, questions citing it, of the industry's questions | 3 of 10 | `top_reg_domains_by_industry/legs/r2_chatgpt/dental_aesthetics/[reg_domain=cpf.gov.sg]/questions_citing` ; `collection/questions/per_industry_per_round/r2` |
| r1_chatgpt, family_law: judiciary.gov.sg, questions citing it, of the industry's questions | 10 of 12 | `top_reg_domains_by_industry/legs/r1_chatgpt/family_law/[reg_domain=judiciary.gov.sg]/questions_citing` ; `collection/questions/per_industry_per_round/r1` |
| r1_google_ai_mode, family_law: judiciary.gov.sg, questions citing it, of the industry's questions | 5 of 12 | `top_reg_domains_by_industry/legs/r1_google_ai_mode/family_law/[reg_domain=judiciary.gov.sg]/questions_citing` ; `collection/questions/per_industry_per_round/r1` |
| r2_chatgpt, family_law: judiciary.gov.sg, questions citing it, of the industry's questions | 7 of 10 | `top_reg_domains_by_industry/legs/r2_chatgpt/family_law/[reg_domain=judiciary.gov.sg]/questions_citing` ; `collection/questions/per_industry_per_round/r2` |
| r1_chatgpt, family_law: ask.gov.sg, questions citing it, of the industry's questions | 5 of 12 | `top_reg_domains_by_industry/legs/r1_chatgpt/family_law/[reg_domain=ask.gov.sg]/questions_citing` ; `collection/questions/per_industry_per_round/r1` |
| r2_chatgpt, family_law: agc.gov.sg, questions citing it, of the industry's questions | 4 of 10 | `top_reg_domains_by_industry/legs/r2_chatgpt/family_law/[reg_domain=agc.gov.sg]/questions_citing` ; `collection/questions/per_industry_per_round/r2` |
| r2_chatgpt, tuition_education: moe.gov.sg, questions citing it, of the industry's answered questions | 3 of 9 | `top_reg_domains_by_industry/legs/r2_chatgpt/tuition_education/[reg_domain=moe.gov.sg]/questions_citing` ; `overview/r2_chatgpt/answered_by_industry/tuition_education` |
| r2_chatgpt, tuition_education: moe.edu.sg, questions citing it, of the industry's answered questions | 2 of 9 | `top_reg_domains_by_industry/legs/r2_chatgpt/tuition_education/[reg_domain=moe.edu.sg]/questions_citing` ; `overview/r2_chatgpt/answered_by_industry/tuition_education` |
| r2_chatgpt, tuition_education: seab.gov.sg, questions citing it, of the industry's answered questions | 2 of 9 | `top_reg_domains_by_industry/legs/r2_chatgpt/tuition_education/[reg_domain=seab.gov.sg]/questions_citing` ; `overview/r2_chatgpt/answered_by_industry/tuition_education` |
| r2_chatgpt, b2b_saas: iras.gov.sg, questions citing it, of the industry's questions | 5 of 10 | `top_reg_domains_by_industry/legs/r2_chatgpt/b2b_saas/[reg_domain=iras.gov.sg]/questions_citing` ; `collection/questions/per_industry_per_round/r2` |
| r2_chatgpt, b2b_saas: cpf.gov.sg, questions citing it, of the industry's questions | 3 of 10 | `top_reg_domains_by_industry/legs/r2_chatgpt/b2b_saas/[reg_domain=cpf.gov.sg]/questions_citing` ; `collection/questions/per_industry_per_round/r2` |
| r2_chatgpt, b2b_saas: mom.gov.sg, questions citing it, of the industry's questions | 2 of 10 | `top_reg_domains_by_industry/legs/r2_chatgpt/b2b_saas/[reg_domain=mom.gov.sg]/questions_citing` ; `collection/questions/per_industry_per_round/r2` |
| r2_chatgpt, b2b_saas: imda.gov.sg, questions citing it, of the industry's questions | 2 of 10 | `top_reg_domains_by_industry/legs/r2_chatgpt/b2b_saas/[reg_domain=imda.gov.sg]/questions_citing` ; `collection/questions/per_industry_per_round/r2` |
| r2_chatgpt, dental_aesthetics: fda.gov, questions citing it, of the industry's questions | 3 of 10 | `top_reg_domains_by_industry/legs/r2_chatgpt/dental_aesthetics/[reg_domain=fda.gov]/questions_citing` ; `collection/questions/per_industry_per_round/r2` |
| r1_chatgpt, ecommerce: nea.gov.sg, questions citing it, of the industry's questions | 3 of 12 | `top_reg_domains_by_industry/legs/r1_chatgpt/ecommerce/[reg_domain=nea.gov.sg]/questions_citing` ; `collection/questions/per_industry_per_round/r1` |
| r1_chatgpt, family_law: doylesguide.com, questions citing it, of the industry's questions | 1 of 12 | `top_reg_domains_by_industry/legs/r1_chatgpt/family_law/[reg_domain=doylesguide.com]/questions_citing` ; `collection/questions/per_industry_per_round/r1` |
| r1_chatgpt, family_law: chambers.com, questions citing it, of the industry's questions | 1 of 12 | `top_reg_domains_by_industry/legs/r1_chatgpt/family_law/[reg_domain=chambers.com]/questions_citing` ; `collection/questions/per_industry_per_round/r1` |
| r1_chatgpt, tuition_education: channelnewsasia.com, questions citing it, of the industry's questions | 2 of 12 | `top_reg_domains_by_industry/legs/r1_chatgpt/tuition_education/[reg_domain=channelnewsasia.com]/questions_citing` ; `collection/questions/per_industry_per_round/r1` |
| r1_google_ai_mode, ecommerce: hardwarezone.com.sg, questions citing it, of the industry's questions | 1 of 12 | `top_reg_domains_by_industry/legs/r1_google_ai_mode/ecommerce/[reg_domain=hardwarezone.com.sg]/questions_citing` ; `collection/questions/per_industry_per_round/r1` |
| Domains cited by both engines in R1 family law (singaporelegaladvice.com is one) | 7/44 (15.9%) | `engine_overlap_r1/family_law/set_level_reg_domains_cited_by_both` |

## Ledger · 8. Page teardowns (R1, 92 pages)

| What | Value | `stats.json` key |
|---|---|---|
| Pages | 92 | `cited_page_teardowns_r1/all/pages` |
| All, owner business_own_site | 63/92 (68.5%) | `cited_page_teardowns_r1/all/owner/business_own_site` |
| All, owner third_party_media_or_directory | 16/92 (17.4%) | `cited_page_teardowns_r1/all/owner/third_party_media_or_directory` |
| All, owner government_or_public | 13/92 (14.1%) | `cited_page_teardowns_r1/all/owner/government_or_public` |
| chatgpt_only, pages | 35 | `cited_page_teardowns_r1/by_cited_by/chatgpt_only/pages` |
| chatgpt_only, owner business_own_site | 20/35 (57.1%) | `cited_page_teardowns_r1/by_cited_by/chatgpt_only/owner/business_own_site` |
| chatgpt_only, owner third_party_media_or_directory | 8/35 (22.9%) | `cited_page_teardowns_r1/by_cited_by/chatgpt_only/owner/third_party_media_or_directory` |
| chatgpt_only, owner government_or_public | 7/35 (20.0%) | `cited_page_teardowns_r1/by_cited_by/chatgpt_only/owner/government_or_public` |
| google_ai_mode_only, pages | 42 | `cited_page_teardowns_r1/by_cited_by/google_ai_mode_only/pages` |
| google_ai_mode_only, owner business_own_site | 34/42 (81.0%) | `cited_page_teardowns_r1/by_cited_by/google_ai_mode_only/owner/business_own_site` |
| google_ai_mode_only, owner third_party_media_or_directory | 7/42 (16.7%) | `cited_page_teardowns_r1/by_cited_by/google_ai_mode_only/owner/third_party_media_or_directory` |
| google_ai_mode_only, owner government_or_public | 1/42 (2.4%) | `cited_page_teardowns_r1/by_cited_by/google_ai_mode_only/owner/government_or_public` |
| both_engines, pages | 15 | `cited_page_teardowns_r1/by_cited_by/both_engines/pages` |
| both_engines, owner business_own_site | 9/15 (60.0%) *(small)* | `cited_page_teardowns_r1/by_cited_by/both_engines/owner/business_own_site` |
| both_engines, owner third_party_media_or_directory | 1/15 (6.7%) *(small)* | `cited_page_teardowns_r1/by_cited_by/both_engines/owner/third_party_media_or_directory` |
| both_engines, owner government_or_public | 5/15 (33.3%) *(small)* | `cited_page_teardowns_r1/by_cited_by/both_engines/owner/government_or_public` |
| chatgpt_only business pages: product/service detail | 14/20 (70.0%) *(small)* | `cited_page_teardowns_r1/by_cited_by/chatgpt_only/page_kind_of_business_own_site_pages/product_or_service_detail_page` |
| google_ai_mode_only business pages: article | 20/34 (58.8%) | `cited_page_teardowns_r1/by_cited_by/google_ai_mode_only/page_kind_of_business_own_site_pages/article` |
| google_ai_mode_only business pages: comparison | 5/34 (14.7%) | `cited_page_teardowns_r1/by_cited_by/google_ai_mode_only/page_kind_of_business_own_site_pages/comparison` |
| google_ai_mode_only business pages: best_list | 4/34 (11.8%) | `cited_page_teardowns_r1/by_cited_by/google_ai_mode_only/page_kind_of_business_own_site_pages/best_list` |
| All, has_html_table | 47/89 (52.8%) | `cited_page_teardowns_r1/all/has_html_table` |
| All, has_faq_block | 44/81 (54.3%) | `cited_page_teardowns_r1/all/has_faq_block` |
| All, earliest_quoted_line_in_top_30pct | 65/82 (79.3%) | `cited_page_teardowns_r1/all/earliest_quoted_line_in_top_30pct` |
| All, earliest_quoted_line_in_top_10pct | 41/82 (50.0%) | `cited_page_teardowns_r1/all/earliest_quoted_line_in_top_10pct` |

## Ledger · 9. Dental page types

| What | Value | `stats.json` key |
|---|---|---|
| r1_chatgpt dental citations | 50 | `dental_page_types/r1_chatgpt/citations` |
| r1_chatgpt, One question, one page | 7/50 (14.0%) | `dental_page_types/r1_chatgpt/top_page_types/0` |
| r1_chatgpt, Definition page | 7/50 (14.0%) | `dental_page_types/r1_chatgpt/top_page_types/1` |
| r1_chatgpt, Price guide page | 6/50 (12.0%) | `dental_page_types/r1_chatgpt/top_page_types/2` |
| r1_chatgpt, Single-service price page | 5/50 (10.0%) | `dental_page_types/r1_chatgpt/top_page_types/3` |
| r1_chatgpt, Subsidy and limit rules page | 5/50 (10.0%) | `dental_page_types/r1_chatgpt/top_page_types/4` |
| r1_google_ai_mode dental citations | 52 | `dental_page_types/r1_google_ai_mode/citations` |
| r1_google_ai_mode, Price guide page | 16/52 (30.8%) | `dental_page_types/r1_google_ai_mode/top_page_types/0` |
| r1_google_ai_mode, Single-service price page | 7/52 (13.5%) | `dental_page_types/r1_google_ai_mode/top_page_types/1` |
| r1_google_ai_mode, Booking product page (label outside the 46 types) | 6/52 (11.5%) | `dental_page_types/r1_google_ai_mode/top_page_types/2` |
| r1_google_ai_mode, Comparison page (A vs B) | 5/52 (9.6%) | `dental_page_types/r1_google_ai_mode/top_page_types/3` |
| r1_google_ai_mode, Google internal card (label outside the 46 types) | 4/52 (7.7%) | `dental_page_types/r1_google_ai_mode/top_page_types/4` |
| r2_chatgpt dental citations | 43 | `dental_page_types/r2_chatgpt/citations` |
| r2_chatgpt, Definition page | 9/43 (20.9%) | `dental_page_types/r2_chatgpt/top_page_types/0` |
| r2_chatgpt, One question, one page | 6/43 (14.0%) | `dental_page_types/r2_chatgpt/top_page_types/1` |
| r2_chatgpt, Manufacturer / brand product page (label outside the 46 types) | 4/43 (9.3%) | `dental_page_types/r2_chatgpt/top_page_types/2` |
| r2_chatgpt, Device and product regulatory documents | 4/43 (9.3%) | `dental_page_types/r2_chatgpt/top_page_types/3` |
| Catalogue page types | 46 | `page_type_catalogue/types` |
| Tier A | 9 | `page_type_catalogue/by_evidence_tier/A` |
| Tier B | 33 | `page_type_catalogue/by_evidence_tier/B` |
| Tier C | 4 | `page_type_catalogue/by_evidence_tier/C` |

## Ledger · Industry cards (extra rows)

| What | Value | `stats.json` key |
|---|---|---|
| dental_aesthetics, URLs shared between engines | 6/96 (6.2%) | `engine_overlap_r1/dental_aesthetics/per_question_urls_shared` |
| family_law, URLs shared between engines | 6/106 (5.7%) | `engine_overlap_r1/family_law/per_question_urls_shared` |
| tuition_education, URLs shared between engines | 6/116 (5.2%) | `engine_overlap_r1/tuition_education/per_question_urls_shared` |
| b2b_saas, URLs shared between engines | 1/94 (1.1%) | `engine_overlap_r1/b2b_saas/per_question_urls_shared` |
| ecommerce, URLs shared between engines | 0/95 (0.0%) | `engine_overlap_r1/ecommerce/per_question_urls_shared` |
| tuition_education, R1 ChatGPT, commercial | 57/74 (77.0%) | `site_type_mix_by_industry/r1_chatgpt/tuition_education/mix/commercial_media_other` |
| b2b_saas, R1 ChatGPT, commercial | 49/55 (89.1%) | `site_type_mix_by_industry/r1_chatgpt/b2b_saas/mix/commercial_media_other` |
| ecommerce, R1 ChatGPT, commercial | 60/68 (88.2%) | `site_type_mix_by_industry/r1_chatgpt/ecommerce/mix/commercial_media_other` |

## Ledger · 10. Language

| What | Value | `stats.json` key |
|---|---|---|
| r1_chatgpt, en questions | 53 | `site_type_mix_by_language/r1_chatgpt/en/questions` |
| r1_chatgpt, en, government + public | 99/274 (36.1%) | `site_type_mix_by_language/r1_chatgpt/en/mix/government_plus_public_nonprofit` |
| r1_chatgpt, zh questions | 6 | `site_type_mix_by_language/r1_chatgpt/zh/questions` |
| r1_chatgpt, zh, government + public | 18/33 (54.5%) | `site_type_mix_by_language/r1_chatgpt/zh/mix/government_plus_public_nonprofit` |
| r1_google_ai_mode, en questions | 49 | `site_type_mix_by_language/r1_google_ai_mode/en/questions` |
| r1_google_ai_mode, en, government + public | 18/188 (9.6%) | `site_type_mix_by_language/r1_google_ai_mode/en/mix/government_plus_public_nonprofit` |
| r1_google_ai_mode, zh questions | 6 | `site_type_mix_by_language/r1_google_ai_mode/zh/questions` |
| r1_google_ai_mode, zh, government + public | 9/31 (29.0%) | `site_type_mix_by_language/r1_google_ai_mode/zh/mix/government_plus_public_nonprofit` |
| r2_chatgpt, en questions | 42 | `site_type_mix_by_language/r2_chatgpt/en/questions` |
| r2_chatgpt, en, government + public | 138/219 (63.0%) | `site_type_mix_by_language/r2_chatgpt/en/mix/government_plus_public_nonprofit` |
| r2_chatgpt, zh questions | 5 | `site_type_mix_by_language/r2_chatgpt/zh/questions` |
| r2_chatgpt, zh, government + public | 21/22 (95.5%) *(small)* | `site_type_mix_by_language/r2_chatgpt/zh/mix/government_plus_public_nonprofit` |
| r1_chatgpt like for like (dental, family law, tuition), en, government + public | 85/151 (56.3%) | `site_type_mix_by_language_like_for_like/r1_chatgpt/en/mix/government_plus_public_nonprofit` |
| r1_chatgpt like for like, zh, government + public | 18/33 (54.5%) | `site_type_mix_by_language_like_for_like/r1_chatgpt/zh/mix/government_plus_public_nonprofit` |
| r1_google_ai_mode like for like, en, government + public | 18/121 (14.9%) | `site_type_mix_by_language_like_for_like/r1_google_ai_mode/en/mix/government_plus_public_nonprofit` |
| r1_google_ai_mode like for like, zh, government + public | 9/31 (29.0%) | `site_type_mix_by_language_like_for_like/r1_google_ai_mode/zh/mix/government_plus_public_nonprofit` |
| r2_chatgpt like for like (definition, rules, checklist), en, government + public | 47/57 (82.5%) | `site_type_mix_by_language_like_for_like/r2_chatgpt/en/mix/government_plus_public_nonprofit` |
| r2_chatgpt like for like, zh, government + public | 21/22 (95.5%) *(small)* | `site_type_mix_by_language_like_for_like/r2_chatgpt/zh/mix/government_plus_public_nonprofit` |
