# RESULT R3207

- 时间：2026-12-19 22:58 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 35（SmartFollow 17、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 0、五核心栏 KW 0、Mentions 0 + 候选复核 14）
- GetXAPI: balance_total 128.275 -> 128.233 | spendUsdEst≈0.0330
- smartFollow: {"calls": 17, "newHits": 0, "errors": 1}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2431 -> 2481 (kept=50)
- laneReads: {"LayerZero": false, "Tape/电路": false, "GIWA": false, "DogeEVM": false, "BTC": false, "Starknet": false, "kwCore_打新": false, "kwCore_挖矿": false, "kwCore_台子/Meme": false, "kwCore_CAS20": false, "kwCore_GO盘": false, "kwCore_Elysium": false}
- keywordPromoted=0 nonNft=0 | keywordSentToDs=0 | nonKwSentToDs=7 (probed=9)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=7 | dsFallback=false
- docsSynced: true (candidates=426, bytes=2955197)

## 新收录 (0 张)

- 无新增收录

## 观察 / 拒绝

- watch (2): @dmlsyndicate（alpha聚合/联动号，发布他人 Robinhood 链 NFT 合作预告但非自有 mint，先列观察）, @Kyotoplacet0p（极低粉神秘号，bio 标 {Genesis}、发图 'Black engine'，被聪明号追踪，但无官网无项目说明只能观察）
- reject (5): @Prius633372（个人KOL/接商务合作账号，内容是转发评论他人项目，并非项目官方号，无自有发行）, @0xKnownxd（个人内容创作者/NFT 交易员，每日点评他人 mint，非项目官方号）, @goblinverse（零推文、关注 1、无官网无任何项目定位，无可用信息无法建卡）, @just_zazi（个人生活账号，仅申请他人白名单，无自有项目）, @saprmarks（Anthropic AI 安全研究员个人号，讨论 AI 监管政策，与打新无关）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3208)：ufNext=2481, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['GO盘']
