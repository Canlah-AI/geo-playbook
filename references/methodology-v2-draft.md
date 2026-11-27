# Canlah GEO 方法论 v2 草稿 — 从 Playbook v1.0 开始 patch，不重写

日期：2026-11-06
底版：Canlah GEO Playbook v1.0, 2026-09, https://canlah.ai/playbook/
证据底座：110 个新加坡买家问题，2026-09-23，917 条引用记录，141 个 ChatGPT 答案；开放数据 DOI 10.5281/zenodo.23005020；Playbook DOI 10.5281/zenodo.23005022
本次轮询：社交媒体（Instagram / Threads / Facebook，2026-10-01 至 11-06）+ 全网权威来源（2026-10 至 11），三路并行，只读，未发帖/未联系任何人

## 一句话结论

从 playbook 开始是对的。v1.0 的骨架是对的，而且是全网少有的、有实测数据、有 DOI、有合规分层的版本。v2 不需要重写，只需要做一次 v1.1 patch：把 4 个已经过时的说法撤下来，把 4 个引擎的打法分开，把行业矩阵补全，再加一次新的实测 Round 2。

## 1. Playbook v1.0 现在是什么

- 位置：官网 https://canlah.ai/playbook/（General Edition），另有 Dental 版 /playbook/dental/、Law 版 /playbook/law/；PDF/MD（EN+ZH）冻结在 v1.0；中文版走 `[...locale]` 路由
- 仓库：`Canlah-AI/canlah-website`（HEAD 11458e2，2026-11-06），章节源码在 `apps/canlah-web/public/playbook/*.md`（17 章，Ch 0–8 + 附录 A–D）；机器可读版在 `packages/playbook-core/data/playbook.json`；另有独立仓库 `Canlah-AI/geo-playbook`（AI 助手版，含 SKILL.md）
- 结构：Ch 0 先合规分流 → Ch 1 AI 怎么挑答案 → Ch 2 让 AI 读得到你的站 → Ch 3 身份统一 → Ch 4 锁定 30 个买家问题 → Ch 5 写页面（46 种页面类型，6 大类 / 3 层证据，9 个 Tier-A 蓝图）→ Ch 6 站外（进 AI 已引用的前 20 个页面）→ Ch 7 每月重测 → Ch 8 新行业怎么做
- 核心框架（保留）：
  1. 分引擎：ChatGPT 引官方/源头页，Google AI Mode 引汇总/商业页，各做各的
  2. 锁定 30 问基线，每月重问同一批问题，用 3 个分开的数判断（被点名次数 / 前 20 引用页里提到你的次数 / AI 说错的事实→记 0），绝不合成一个总分
  3. 合规先行：三档模型（不管制 / 部分管制 / 严格管制），每句话贴合规标签
  4. 价格页优先；答案先行，放在页面前 30%
  5. “谁最好？”在站外赢，不靠自己写一篇 “best” 页
- 核心数字（2026-09-23）：ChatGPT 与 AI Mode 对同一问题共享 URL 仅 19/507（3.7%）；同一问题的 Google 前 10 覆盖了 AI Mode 引用的 89/219（41%），只覆盖了 ChatGPT 引用的 22/307（7.2%）
- 已有行业版：Dental、Law；附录 C 有 5 行业对照表（牙科、家事法、补习、B2B SaaS、电商）

## 2. 本轮轮询确认的、v1.0 之后变了的事

### 2.1 “+40% 提升”不能再当承诺讲 — 最重要的修正
- 来源：Princeton 等 KDD 2024 原研究，GEO-bench 1 万查询、5 个检索源、模拟引擎。加引用 +41%、加统计 +33%、加来源 +28–30%，指标是“在答案里占的字数份额”，且只在“已被检索到”之后才成立。
- 反证：C-SEO Bench（NeurIPS 2025，1,921 查询、6 领域、9 种方法）——多数方法“基本没有增益”，54 个 case 里只有 3 个显著；加统计在 24 个设置里有 19 个反而降排名；越多网站用同一招，收益越趋近于零。2026 年 9 月控制篇幅的复现： pooled effect 接近零（引用 −0.325pp、统计 −0.276pp）。45 篇研究的综述（Martinez, arXiv:2607.14035）：“没有一种技术显示出稳定的、跨平台的、纵向的因果效应。”
- v2 写法：把 +40% 降为“实验室上限，有条件、只在已被检索后成立、现代引擎上未复现”。战术本身保留为“可引用性卫生”（具名专家、有来源的数字、原始链接），去掉百分比承诺。

### 2.2 引用和排名已经脱钩，而且脱钩在加速
- Ahrefs：AI Overview 引用同时在 Google 前 10 的比例，2025-07 的 76% → 2026-03 的 37.9%；BrightEdge 2026-02 测到约 17%。Ahrefs 15,000 prompts：ChatGPT/Gemini/Copilot 引用的 URL 只有 12% 在同一查询的 Google 前 10，Perplexity 是例外（28.6%），ChatGPT 8.0%、Gemini 8.6%。
- 原因：query fan-out——一个问题被拆成多个子查询，为子查询排名的页面会被引用。
- Canlah 自己的数更极端（ChatGPT 7.2%），方向一致。v2 要明说：排名 ≠ 引用。

### 2.3 引擎之间互相不认账，今天和明天也不一样
- 跨平台来源重叠 Jaccard <0.2（11,500 真实查询，Grossman et al., SIGIR 2026）；Writesonic 161,286 prompts：4 个引擎对同一问题引用相同域名的只有 3.8%。
- 逐日波动：引用来源隔天重叠只有 34–42%；两个月后重跑，AI Overview 页面重叠 18%，自然排名 45%。SparkToro/Gumshoe（2026-01，2,961 次运行）：同一品牌问题问 100 次，出现同一份品牌名单的概率 <1/100，顺序相同约 1/1,000。
- v2 写法：按引擎、按问题报分布/区间，每个问题至少重复 3 次，每周测，单张截图不算测量。这是 v1.0 已有的纪律，v2 要在客户报告里写死。

### 2.4 真正能过关的门槛：相关性、位置、价格、新鲜度
- SIGIR 2026（Vishwakarma et al., Sprinklr），252,000 组配对试验、6 个模型、18 个因素、检索已解决的前提下：四个稳定门槛是话题相关性、列表/上下文位置、明确的价格信息、最近的时间戳。完整性和信任信号是次要增益；只改格式对“引用谁”基本没用。
- 位置效应在实验室里极端（排第一 vs 第二，被先引用的几率差 1,795 倍以上），但站长控制不了位置，位置来自检索/重排。
- 另一组预印本说结构帮助“被检索到”（Yonsei 检索命中率 +~22%；Berkeley 结构因素与引用相关 0.63–0.68）。v2 的调和写法：结构为可检索性服务，事实为可引用性服务；不要把排版当引用杠杆卖。

### 2.5 llms.txt 和“AI 专用 schema”已死，别再当 GEO 卖点
- Google 2026-06 指引原话：不需要新建机器可读文件、AI 文本文件、标记或 Markdown；AI 功能不需要额外 schema。
- Ahrefs 2026-06，137,210 个域名：97% 的 llms.txt 在 2026-05 收到 0 次请求。SE Ranking 约 30 万域名：采用率 10.13%，无可测引用效应。Otterly：62,100 次 AI 爬虫请求里只有 84 次（0.1%）找 llms.txt。
- Ahrefs 2026-05 配对试验：1,885 个已被引用的页面加 JSON-LD schema，无实质提升（AI Overviews −4.6%，AI Mode +2.4%，ChatGPT +2.2%，后两者在噪声内）。
- 例外：llms.txt 对写代码的 agent（Cursor、Claude Code）读文档有用，不是搜索引用战术。Schema 保留给 rich result / Merchant Center / 本地，别贴 GEO 标签。

### 2.6 爬虫是硬门槛，2026 年又变严了
- GPTBot、ClaudeBot、PerplexityBot 不执行 JavaScript（Vercel + MERJ，5 亿+次抓取）；Gemini 是例外。只用 JS 渲染或图片放的价格/规格，AI 看不见。
- 分清机器人：训练用 GPTBot vs 搜索用 OAI-SearchBot vs 用户触发的 ChatGPT-User；ClaudeBot / Claude-SearchBot；PerplexityBot / Perplexity-User；Google-Extended（Gemini 训练/ grounding，独立于 Googlebot）。
- Cloudflare：2026-09-15 起新域名默认拦训练/agent 机器人（搜索机器人仍放行）。Google Search Console 的生成式 AI 退出控制 2026-06-03 公布、08-31 全量，默认 Include，要核查没被设成 Exclude。
- 这是 v1.0 Ch 2 已有的 pass/fail 项，v2 保留在最前面。

### 2.7 引用大多不在你自己站上
- 85.7% 的引用指向品牌不拥有的站；约 80% 来自约 18% 的域名。赚来的媒体 72–92%，自有站 18–27%。Canlah Playbook：84% 的 AI 引用来自别人写你，0.3% 来自付费投放。
- Ahrefs 2026-09 前 50 引用源：AI Overviews——YouTube 22.9%、Reddit 18.5%、Facebook 10.1%；ChatGPT——Reddit 16.8%、Wikipedia 7.0%；Perplexity——Reddit 21.6%、YouTube 20.8%。
- 品牌提及与 AI 可见度的相关性高于外链（7.5 万品牌：YouTube 提及 r≈0.74，品牌 web 提及 0.656–0.709，Domain Rating 0.266–0.326），但只是相关，不是已证实的因果。
- 波动警告：Reddit 在 ChatGPT 引用里的份额 2026-08 中从 3.8% 跌到 0.5%；YouTube 在 AI Mode 引用里的份额 09-01 的 13.5% 跌到 09-16 起的每天 3.4–3.9%。别把策略押在某一个平台某一个月的份额上。
- 本地例外：第一方站占本地引用的 44%，listing 占 42%。

### 2.8 测量：固定问题集 + 重复跑 + 分引擎（已有共识）
- 问题集：Canlah 最低 30 条（≥60% 带地点、≥30% 带价格）到企业级 50–150 条；按行业段 25–100 条。问题来自真实买家原话（销售电话、客服工单、Search Console、自动补全），绝不让 AI 自己编。
- 重复：每个问题每个引擎至少跑 3 次；每周至少一次，竞争激烈的品类每天；每月太慢。报提及频率/分布，不报单次答案。
- 每条答案记：提到品牌了吗？带链接引用了吗？引了哪个 URL？在答案里排第几？事实对吗？对手/第三方是谁？
- 指标：Mention Rate（提到品牌答案数 / 全部答案数）；Citation Rate（链到你站的答案数 / 全部答案数）；AI Share of Voice（你的提及数 / 同类总提及数 ×100，同一问题集、同一引擎、同一周）；Accuracy（价格/规格/营业时间错了就记 0）；Prompt Coverage。
- 第一方数据：Google Search Console 的 Search Generative AI 报告（2026-06-03 上线、08-31 全量）——只有展示量、页面、国家、设备、日期，没有点击、没有查询词。GA4 看 chatgpt.com / perplexity.ai / gemini.google.com 的引荐。
- 付费工具（2026）：Profound、Peec.ai、Otterly.ai、AthenaHQ、Chatbeat、Semrush AI Visibility Toolkit、Ahrefs Brand Radar、Similarweb。提醒：独立横评发现 ChatGPT/Perplexity 有明显漏报，买之前按引擎核查覆盖率。

### 2.9 零点击是真的，引用能缓冲但抹不掉
- SparkToro 2026-06（Similarweb 面板）：2026 年初 68% 的美国 Google 搜索无点击，2024 年是 60%。Pew 2025-07（68,879 次搜索）：有 AI Overview 时点任何链接的只有 8%，没有时 15%。
- Seer 2026（53 个品牌、547 万查询）：被 AI Overview 引用，单位展示的自然点击比同页未被引用高约 120%，但仍比“没有 AI Overview 的页面”低 38%。两者都是相关，不是因果。
- AI 引荐访客转化更好（Adobe：2025 假日季 AI 引荐流量同比 +693%；AI 引荐访客转化高约 42%）。v2 报告口径：被点名是奖品（Pew：AI Overview 访问里点链接的约 1%），要把可见度连到 pipeline/收入，别只报提及数。

## 3. 分引擎打法（社交轮询 + 全网一致的方向）

| 引擎 | 它偏好看什么 | v2 动作 |
|---|---|---|
| Perplexity | 新鲜的 web 引用：文章、新闻稿、发布 | 新内容、新闻稿、及时更新；别指望老页面 |
| Google AI Overviews | 自家站结构：schema / FAQ、能进摘要的页面 | 结构清晰、答案先行；但别把 schema 当 GEO 杠杆 |
| ChatGPT | 既有知识 + 声誉 / 评论 / 提及 | 站外提及、榜单、Reddit/YouTube、评论；同一问题在各引擎答案完全不同，单引擎赢了不算赢 |
| Gemini | Google 生态：Business Profile、评论、YouTube | GBP、评论、YouTube 一起做 |
| Claude / Copilot | 覆盖率低，暂作观察项 | 先测，不单独立章节 |

社交实测小例子（n=1 提示，仅作示意）：同一问题“世界上最好的律所是哪家？”在 ChatGPT / Perplexity / AI Overviews / Gemini 给出完全不同的所名。另一组：ChatGPT 引 “Acme/Northline”，Perplexity 引 “Kitebase/Orbily” 且跳过 Acme——来源池不同（ChatGPT：榜单；Perplexity：Reddit/YouTube；Gemini：kitebase.in）。实用方法：每引擎问 10 个购买问题，赢“2 个以上引擎都引”的重叠区。

Google 自己的动向（2026-10-15，Hema Budaraju）：AI Overviews 与 AI Mode 内链更多、更高，测试“官方页面”专区，新闻轮播铺开；Preferred Sources 使用量自 1 月起涨 7 倍，偏好来源链接点击率高约 2 倍。但 Search Console 仍只报展示、不报点击——引用份额，不是流量，是可测 KPI。

## 4. 行业矩阵（v2 的核心新增）

曝光度排序在多个数据集里稳定，具体百分比不稳定——用排序，不用小数点。

| 行业 | AI Overview 曝光（2026-Q1 汇总） | 买家问什么 | 引擎要的证据 | 格式 / 合规 |
|---|---|---|---|---|
| 医疗健康 | ~88%，最高 | 症状、治疗、恢复、选哪家 | 具名医生审核、资质、审核日期、临床指南/同行评审引用 | E-E-A-T 最重；新加坡 HCSA s.31：只有持牌人/授权人能打广告；严格管制下禁 “from” 价、价格区间、 testimonials、before-after、对比。Canlah 牙科版：ChatGPT 引政府/公共 76%（38/50），AI Mode 引诊所 75%（39/52） |
| 教育 | ~83%（一年前 ~18%） | 课程、费用、成果、录取 | 成果、费用、认证、带日期的事实 | 长决策周期；季节性测量窗口会误导 |
| B2B SaaS | ~82%（一年前 ~36%） | 最适合某场景的工具、vs/替代品、价格、集成、安全 | 场景 + 诚实对比/替代品页、公开定价、文档/更新日志、纯文本安全页 | 公开价格——57% 的 B2B SaaS 不公开（Pepper，n=169，59 家 SaaS），是各行业最高；G2：51% 的 B2B 决策者更常先问 AI 聊天机器人而不是 Google（2026-04，之前 29%） |
| 金融 / 保险 | ~55–63%，中曝光、极高价值 | 解释、费率对比、选哪家 | 专家审核过的费率/条款（文本 + 日期）、计算器/算例、披露 | E-E-A-T 最重；每条主张都要签核；节奏慢；准确率就是指标（过期费率 = 伤害） |
| 电商 | 信息型 ~23%；交易型 ~14%，持平 | 按需求/预算/约束选哪个；“X 值不值” | 完整一致的产品数据：规格、尺寸、材质、价格、库存、运费/退货（文本）+ Merchant Center feed 与页面一致 | 两条路：可爬的产品/分类页（Canlah 12 问研究：ChatGPT 引用里 54% 是产品页）vs merchant feed / Shopping 卡片（AI Mode：44% Shopping 卡片，与 ChatGPT 共享 URL 为 0）。研究阶段投入，不是结账。视频：长视频占 YouTube 引用的 94%，Shorts 5.7% |
| 本地 / 服务 | 4–8% | 附近、现在开着吗、价格、接不接保险 | GBP / Bing Places + 全网一致的 NAP、一地一页、描述真实工作的评论 | 低曝光 ≠ 单子没价值，但 Maps/评论/距离仍说了算；ChatGPT 只推荐多地点品牌 1.2% 的门店，Google 3-Pack 是 35.9%。Canlah 本地发现：3,452 条真实 4.5★+ 评论的餐饮集团，49 次探测 0 次被推荐——评论 alone 不产生推荐 |
| 制造 / B2B 技术 | 不在曝光前列；高意向 | 供应商、工艺对比、认证 | 每道工艺的可爬能力页：材料、公差、批量、交期、ISO 范围；带可测结果的案例 | 只放 PDF 目录会输；把事实搬进可爬页面 |

跨行业通用：
- 提问措辞决定页面类型：只问价格 + “谁最好”，只能触达 46 种页面类型里的 9 种；加上 “what is / how do I” 才能触达另外 33+ 种。
- 管制行业先定严格程度再写（Playbook Ch 0）：太松有罚款风险，太严只损失战术。
- B2B SaaS 对比/定义/定价逻辑页是被引主力，写成“一句话能被完整引用”的样子；电商是技术问题不是文案问题（4MB JS 重页会被截断、规格读不到；把产品链到 Wikidata QID + GS1 GTIN）。
- 法律：自有站/品类站链接占 71%，电商只有 14%；23/32 个被记录答案链到 YouTube 或 Reddit，包括全部 6 个 SaaS 答案——SaaS GEO 必须赢站外提及，不只写自家页。

## 5. v1.0 的缺口（按重要性，已核实）

1. 单次快照，已 stale 约 6 周：核心数字全是 2026-09-23/29；无 Round 2、无 changelog、PDF 冻结在 v1.0。“网页版持续更新”的说法站不住。
2. 引擎覆盖窄于售卖口径：实测只有 ChatGPT + Google AI Mode（API）；未测 Perplexity、Gemini、AI Overviews、Claude、Copilot；首页套餐却卖 ChatGPT + AI Overviews + AI Mode + Gemini。Playbook 目前撑不起 Growth/Full 档的主张。
3. 无结果证据：只有横断面引用计数，0 个前后对比客户案例。首页 “+30% 提升”承诺和博客 “约 15 天出首个引用”没有 playbook 证据挂钩。
4. 行业版太薄：只有 Dental、Law 两个版 + 附录 C 的 5 行业表；官网获客表单列的 F&B/酒店、电商/DTC、教育、专业服务、B2B SaaS 里，F&B、电商、SaaS 没有版，只有 Ch 8 的 DIY 方法。无金融、房地产等。
5. 中文证据极少：6 个中文问题、64 条引用、被引中文页 <5 个（全在 AI Mode）——但服务卖 EN+ZH，牙科版还要求 ZH/ID 页。
6. 每月重测还是手工：Ch 7 定义了噪声带和量尺，但附录 B 只有表头、无可跑的工具/模板，也没链到付费测量产品 DeepAudit。
7. 视频/多模态只有一节：AI Mode 引 YouTube 13/219 次；Ch 6.7 只讲了“具名专家旁白的长视频”，无蓝图、无视频引用测量、无 Shorts/Reels。
8. App 与 API 的差距只说了没解决：Playbook 提醒 ChatGPT/Google App 里的答案可能与 API 测量不同，但所有数字都是 API 的，真实买家体验没测过。
9. 无版本/可发现性卫生：章节页无 changelog、无“上次重测”日期；首页正文没链 playbook；行业版无独立 DOI。

## 6. v2 怎么做：v1.1 patch 清单（建议顺序）

1. **重跑 Round 2，至少 4 个引擎**（ChatGPT、AI Mode、AI Overviews、Perplexity；有条件加 Gemini），同一批 30 问 + 扩到 50–150 问企业集，发布带日期的 changelog；每章加“上次重测”戳。
2. **撤下 4 条过时说法，写进“已退役战术”附录**：① 引用/统计 → +40% 保证；② 排进前 10 就会被引用；③ llms.txt / “AI schema” / 为 AI 切块；④ 排版 / FAQ / 字数 / 作者署名是引用驱动因素；⑤ 关键词堆砌 / 对话语气改写；⑥ 单个 “AI 排名”/单张截图当证据；⑦ 一套 playbook 通吃所有行业。退役清单本身就是可信度资产。
3. **加一页行业矩阵**（第 4 节），链到已有的 Dental、Law、Local、Ecommerce 版；缺的两个版先补：B2B SaaS 和金融（曝光 × 价值最高，SaaS 定价缺口是最便宜的赢点）。
4. **加“波动 / 重复采样”框**（Ch 4 / Ch 7）：SparkToro 与逐日重叠数字，讲清为什么报分布不报单次。
5. **把 §2.4 的调和写进去**：结构为可检索性，事实为可引用性。
6. **发可跑的每月重测套件**，链到 DeepAudit：30 问模板 + 3 次重复记录表 + 3 个数的计算表。
7. **加视频/多模态一章**：长视频蓝图 + 视频引用测量 + Shorts/Reels 定位。
8. **扩中文问题样本**，先测再写中文打法；首页正文加上 playbook 入口。

## 7.  hype / 反 hype 检查单（给客户和销售用）

- “保证被引用”技术上不可能：同一问题问 100 次，同一份品牌名单出现 <1/100。
- 报价前要对方给：问题清单、分母、计算公式、周期。agency 在窗口内的报价：WebFX $3,000/月起，Nine Peaks $3,500–10,000/月，First Page Sage $6,000–12,000/月，Go Fish $8,000+/月，Grow and Convert $10,000/月起，Omniscient $120,000/年起。多数公开结果是匿名百分比。
- 小品牌最大障碍（Neil Patel 2026-10 调查，n=812）：品牌认知不足 32%、独立提及/引用少 24%、原创数据不足 13%、内容资源不足 12%、技术基础弱 8%、测量不清 5%。内容 alone 解决不了品牌/提及薄的问题——这正是 Canlah 自身的位置，方法论里要诚实写出来。
- 工具分层（社交轮询，意见类）：S——Peak AI；A——Ahrefs Brand Radar、Google Merchant Center；B——Otterly、HubSpot AEO；C——Semrush AI Visibility；F——Google Search Console（无 GEO 数据）。免费起步：Search Console 生成式 AI 报告 + Bing Webmaster AI Performance 报告。

## 来源（精选，全部在正文里标了日期与方法）

- Canlah Playbook v1.0 — https://canlah.ai/playbook/ ；Dental https://canlah.ai/playbook/dental/ ；Law https://canlah.ai/playbook/law/ ；数据 https://canlah.ai/data/ai-citations-sg-2026/
- Google Search Central, “Optimizing Your Website for Generative AI Features”, updated 2026-06-29
- Aggarwal et al., GEO, KDD 2024；C-SEO Bench, NeurIPS 2025；Vishwakarma et al., “What Gets Cited”, SIGIR 2026, arXiv:2605.25517；Grossman et al., SIGIR 2026；Chen & Koudas, Univ. of Toronto, arXiv:2610.15033
- Ahrefs AI Overview 引用研究（2025-07 → 2026-03）；BrightEdge 2026-02；Seer Interactive 2026；Pew 2025-07；SparkToro 2026-01 / 2026-06
- AEO HQ, “What Replicates”, 2026-09-28 — https://www.aeohq.ai/articles/what-replicates ；Bemacci, “Beyond SEO: The Science of GEO”, 2026-08 — https://bemacci.com/research/beyond-seo/ ；Metavert, “State of AI Search Citations: Q4 2026”, updated 2026-10 — https://metavert.io/state-of-ai-search-citations
- Cogny GEO Guide 2026 (updated 2026-10)；Mediovsky “Getting quoted by AI” (2026-10-31)；Medium / Alexandr Taraban (2026-10-24)；CourtAvenue Enterprise GEO Guide (~2026-10)；Ansvisor “AI Search Strategy by Industry”, updated 2026-10-21
- 社交：Jason Hennessey Instagram 2026-10-23 / 2026-10-27；SEO to GEO HQ 2026-10-18；Bruno Andrighetti (@tokenbruno) 2026-10-03 / 2026-10-06；Neil Patel Instagram 2026-10-28 (n=812)；Search Engine Land Facebook 2026-10-23；Semrush Facebook 2026-10-06；Threads @med.ner.d 2026-11-01、@levi_leviosa.ai 2026-10-25
- Pepper Q1 2026 七数据集汇总；G2 2026-04；Adobe 2025 假日季；Yext 2025-10；SOCi 2026-01

---
*注：所有数字均为来源方在其标注日期的报告值，未发明。厂商研究/预印本已在正文标注。引用份额跨分母不可直接比较。*
