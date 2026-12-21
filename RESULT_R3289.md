# RESULT R3289

- 时间：2026-12-21 15:59 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 44（SmartFollow 17、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 0、五核心栏 KW 0、Mentions 0 + 候选复核 20）
- GetXAPI: balance_total 121.991 -> 121.938 | spendUsdEst≈0.0420
- smartFollow: {"calls": 17, "newHits": 3, "errors": 1}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 297 -> 347 (kept=50)
- laneReads: {"LayerZero": false, "Tape/电路": false, "GIWA": false, "DogeEVM": false, "BTC": false, "Starknet": false, "kwCore_打新": false, "kwCore_挖矿": false, "kwCore_台子/Meme": false, "kwCore_CAS20": false, "kwCore_GO盘": false, "kwCore_Elysium": false}
- keywordPromoted=0 nonNft=0 | keywordSentToDs=0 | nonKwSentToDs=10 (probed=12)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 | dsFallback=false
- docsSynced: true (candidates=375, bytes=2902501)

## 新收录 (0 张)

- 无新增收录

## 观察 / 拒绝

- watch (0): 无
- reject (10): @tectonicxyz（后量子加密基础设施公司，无代币、无打新/预售，已运营一年，非打新标的。）, @Robodata_（机器人训练数据市场，代币$DATA已在Solana上线并有CA，属已发币上线非打新。）, @IamVeeraa_（个人KOL号，内容为AI视频工具推广与转帖，非项目官号。）, @Therminkdotxyz（$THERMINK已在Ink上线并带CA，属已发币上线Meme，非新打新。）, @Almondgodd（个人研究员账号，讨论意识与AI，非项目官号。）, @santamousesol（$SANTAMOUSE已在Solana上线并有CA，属已发币上线Meme，非新打新。）, @SeizeEndowments（斯坦福教授个人号，非项目官号，无代币打新。）, @afterpartyworld（AI群体玩法游戏，已有$PARTY代币，属游戏+已发币，不收录。）, @rootbitlang（Solana开源编程语言工具，明确无官方代币，属基础设施不收。）, @hydra_ai_base（$HYDRA已在Base上线并带CA，属已发币上线生态盘，非新打新。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3290)：ufNext=347, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['打新']
