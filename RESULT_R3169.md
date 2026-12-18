# RESULT R3169

- 时间：2026-12-19 03:59 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 45（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 0、五核心栏 KW 0、Mentions 0 + 候选复核 20）
- GetXAPI: balance_total 131.297 -> 131.251 | spendUsdEst≈0.0430
- smartFollow: {"calls": 18, "newHits": 3, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 531 -> 581 (kept=50)
- laneReads: {"LayerZero": false, "Tape/电路": false, "GIWA": false, "DogeEVM": false, "BTC": false, "Starknet": false, "kwCore_打新": false, "kwCore_挖矿": false, "kwCore_台子/Meme": false, "kwCore_CAS20": false, "kwCore_GO盘": false, "kwCore_Elysium": false}
- keywordPromoted=0 nonNft=0 | keywordSentToDs=0 | nonKwSentToDs=10 (probed=15)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 | dsFallback=false
- docsSynced: true (candidates=440, bytes=2962026)

## 新收录 (1 张)

- inkubatortech｜inkubator｜@inkubatortech｜台子/Meme｜focus:false｜links.x=https://x.com/inkubatortech｜Ink 链上极早期发射台官号（12-17 新建、4 推、fwing=8），已上线 fair/pump 双发行模式且仍可参与

## 观察 / 拒绝

- watch (1): @ecdlpio（极早期（新建仅4推）AI agent 协作科研平台，现已可接入，但属研究/基础设施而非代币发行，暂列观察）
- reject (8): @justmazer（a16z speedrun 招聘负责人个人号，仅招聘/生活内容，非项目官号）, @Outcomexyz（Hyperliquid 上预测市场产品已上线运行，属老项目，无早期参与入口）, @georgie_healy（AI 播客主持人个人号，非加密项目官号）, @andrasimely（Cyberthrone 创始人个人号，仅 3D 头像展示与旧推「launching soon」，非项目官号）, @Nnewi_City（尼日利亚地方新闻资讯号，与加密打新无关）, @cruelhandeth（Ink Foundation 员工个人号，$TENEO 公售为第三方（Kraken Launch）信息，非项目官号）, @Letta_AI（已成规模的 AI agent 框架公司官号（865 推、无代币/发行），非打新）, @scufffd（pump.fun 代币 PULSE 已发币上线且为个人号自推，非极早期官号）
- 404/失效 (1): @MaskHood_
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3170)：ufNext=581, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['打新']
