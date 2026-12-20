# RESULT R3247

- 时间：2026-12-20 18:59 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 43（SmartFollow 17、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 0、五核心栏 KW 0、Mentions 0 + 候选复核 20）
- GetXAPI: balance_total 125.505 -> 125.462 | spendUsdEst≈0.0410
- smartFollow: {"calls": 17, "newHits": 1, "errors": 1}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1314 -> 1364 (kept=50)
- laneReads: {"LayerZero": false, "Tape/电路": false, "GIWA": false, "DogeEVM": false, "BTC": false, "Starknet": false, "kwCore_打新": false, "kwCore_挖矿": false, "kwCore_台子/Meme": false, "kwCore_CAS20": false, "kwCore_GO盘": false, "kwCore_Elysium": false}
- keywordPromoted=0 nonNft=0 | keywordSentToDs=0 | nonKwSentToDs=10 (probed=14)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 | dsFallback=false
- docsSynced: true (candidates=407, bytes=2936962)

## 新收录 (1 张)

- nocktoshi｜Nocktoshi / NNS｜@nocktoshi｜打新｜focus:false｜links.x=https://x.com/nocktoshi｜官号自建 Nockchain 名称服务 NNS（nns.id），极早期仍在开发并开放参与，符合只认官号+极早期可参与两条。

## 观察 / 拒绝

- watch (0): 无
- reject (9): @NostraaProo（法语体育博彩投注推送号，非加密打新项目，且11条推均为个人/返利活动。）, @Yizhiyangfund（自述为个人KOL/喊单号（4767条推），非项目官号，无自建产品与可参与打新。）, @chasers24k（3961条推的AI开源模型新闻聚合号，非项目官方账号，无自建产品或打新入口。）, @yvngxruddy2_0（个人号自建的工具类产品 Tessera（免费社区/铸造分析），属基础设施工具，未发新资产或可参与打新。）, @Ushah999（NFT 内容创作者/KOL 个人号，GRUBZ 铸造属 @BlowFlyHQ 官方的第三方信息，非本人官号发射。）, @_kodziak（个人号的 touch grass 网页小游戏/解谜项目，属游戏类且无代币或打新参与路径，按规则不收。）, @shaanspatels（Slash 高管个人账号，内容为团队招聘致谢，非项目官号也不涉及早期可参与发行。）, @Thaolarry01（9万条推的 KOL/大使号，内容为 Midnight、Amadeus、Primus 等项目软文，非自身项目官号。）, @dannyengHQ（Affirm 产品经理个人号，讨论 agent/fintech 观点与生活感悟，非项目官号无任何发行。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3248)：ufNext=1364, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['GO盘']
