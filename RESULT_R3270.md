# RESULT R3270

- 时间：2026-12-21 06:29 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 51（SmartFollow 17、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 0、五核心栏 KW 1、Mentions 0 + 候选复核 24）
- GetXAPI: balance_total 123.529 -> 123.473 | spendUsdEst≈0.0490
- smartFollow: {"calls": 17, "newHits": 0, "errors": 1}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2464 -> 2514 (kept=50)
- laneReads: {"LayerZero": false, "Tape/电路": false, "GIWA": false, "DogeEVM": false, "BTC": false, "Starknet": false, "kwCore_打新": false, "kwCore_挖矿": false, "kwCore_台子/Meme": true, "kwCore_CAS20": false, "kwCore_GO盘": false, "kwCore_Elysium": false}
- keywordPromoted=4 nonNft=3 | keywordSentToDs=2 | nonKwSentToDs=10 (probed=17)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=12 ; deepseek-flash(thinking=True) ok n=2 | dsFallback=false
- docsSynced: true (candidates=387, bytes=2914602)

## 新收录 (2 张)

- ink404abyss｜INK404｜@Ink404abyss｜打新｜focus:false｜links.x=https://x.com/Ink404abyss｜今日刚在Ink上线的INK404（$INK404+404只生物NFT）官号，极早期且社区空投抽奖仍可参与。
- skypadx｜Skypad｜@skypadX｜台子/Meme｜focus:false｜links.x=https://x.com/skypadX｜Solana极早期发射台官号：每枚币配AI agent与云电脑，基于OpenAI Skydive，刚发布并仍可参与。

## 观察 / 拒绝

- watch (0): 无
- reject (11): @CryptoClash_ink（项目已发行$CLASH并完成多轮奖励发放与V1榜单，属已上线游戏项目，非极早期打新。）, @JoltedJeremy（创始人的个人号（3D创作者日常），并非EverForm NFT项目官号；个人号不收，应查项目官号。）, @0xDamah（KOL/alpha内容账号，只转发他人项目与合约，非项目官方推特。）, @charge_（Prest加密新银行/支付卡产品已上线运营，属基础设施类，无打新或开盘事件。）, @marksoares（个人号，内容为AI开源倡导(affuture.org)，无项目发售或可参与打新。）, @kobler_official（Bitget EU COO的个人/机构动态号，仅转发行业新闻与祝贺，非项目打新官号。）, @imagineagi（YC孵化B2B内容营销SaaS已正式发布并获投资，非加密打新项目。）, @DamianoNotes（AI内容创作KOL个人号，分享提示词与教程，无项目官方发售。）, @gmi_fun（Solana上集换卡抽卡游戏，属游戏类，且官号0推文无任何可参与开盘信息。）, @novraapp（Solana/EVM代币背书验证工具(基础设施)，自身pump.fun代币已上线，非打新/发射台。）, @novraapp（该账号是 Solana 和 EVM 代币背书验证工具与看板，自己的代币已在 Pump.fun 上线；它属于基础设施，也已经发币上线，不是可参与的极早期打新机会。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3271)：ufNext=2514, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['挖矿']
