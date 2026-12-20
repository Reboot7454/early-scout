# RESULT R3267

- 时间：2026-12-21 04:59 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 49（SmartFollow 17、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 18、六薄栏独立 KW 0、五核心栏 KW 1、Mentions 0 + 候选复核 22）
- GetXAPI: balance_total 123.739 -> 123.683 | spendUsdEst≈0.0470
- smartFollow: {"calls": 17, "newHits": 0, "errors": 1}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2314 -> 2364 (kept=50)
- laneReads: {"LayerZero": false, "Tape/电路": false, "GIWA": false, "DogeEVM": false, "BTC": false, "Starknet": false, "kwCore_打新": false, "kwCore_挖矿": false, "kwCore_台子/Meme": false, "kwCore_CAS20": false, "kwCore_GO盘": true, "kwCore_Elysium": false}
- keywordPromoted=3 nonNft=3 | keywordSentToDs=1 | nonKwSentToDs=10 (probed=17)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=11 ; deepseek-flash(thinking=True) ok n=1 | dsFallback=false
- docsSynced: true (candidates=389, bytes=2916832)

## 新收录 (0 张)

- 无新增收录

## 观察 / 拒绝

- watch (2): @debotscience（这是极早期 Solana 机器人研究官号，发布了多条演示视频，但未见代币、mint、白名单或候补等任何参与入口。）, @gmi_fun（这是账号刚建立的 Solana 抽卡游戏官号，0 条推文、没有预告和参与入口，暂不建卡。）
- reject (10): @Inkintosh（$IKT 已在 otomate 交易、Companion NFT 已发售，项目已上线，属于老项目，并非极早期。）, @BiaLos（这是 NFT 收藏家/艺术家的个人账号，主要内容是转推和评论 Chimera 等项目，并非项目官方账号。）, @CryptoClash_ink（$CLASH 已发币并多次发放奖励，最新推文停留在 9 月，属于已上线且停更的老项目。）, @marksoares（这是个人账号，内容是 AI 开源与监管议题的公共倡导，不属于打新项目官号。）, @kobler_official（这是交易所高管个人账号，发布内容为新闻转发，非项目官号，也没有打新事项。）, @imagineagi（这是已上线的 AI SaaS 产品，属于 B2B 基础设施，且非加密打新项目。）, @DamianoNotes（这是 AI 内容创作者的 KOL 个人账号，以卖 playbook 和推广为主，不属于项目官号，且非打新。）, @SolRanch（这是已上线的 Solana P2E 游戏，$RANCH 池体量巨大，赛事和 Gold Pass 均在运营，已经过了早期，且属于游戏类。）, @briandibriz（这是肯尼亚个人账号，标记为 KW_TierC(GO盘)，内容与项目无关。）, @briandibriz（个人生活号（肯尼亚 TierC GO盘 标记），仅1条原创推文为斯瓦希里语日常视频，无任何项目/打新预告。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3268)：ufNext=2364, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['GO盘']
