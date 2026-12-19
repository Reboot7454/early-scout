# RESULT R3208

- 时间：2026-12-19 23:28 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 36（SmartFollow 17、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 0、五核心栏 KW 0、Mentions 0 + 候选复核 14）
- GetXAPI: balance_total 128.229 -> 128.187 | spendUsdEst≈0.0340
- smartFollow: {"calls": 17, "newHits": 0, "errors": 1}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2481 -> 2531 (kept=50)
- laneReads: {"LayerZero": false, "Tape/电路": false, "GIWA": false, "DogeEVM": false, "BTC": false, "Starknet": false, "kwCore_打新": false, "kwCore_挖矿": false, "kwCore_台子/Meme": false, "kwCore_CAS20": false, "kwCore_GO盘": false, "kwCore_Elysium": false}
- keywordPromoted=0 nonNft=0 | keywordSentToDs=0 | nonKwSentToDs=7 (probed=10)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=7 | dsFallback=false
- docsSynced: true (candidates=422, bytes=2950021)

## 新收录 (0 张)

- 无新增收录

## 观察 / 拒绝

- watch (2): @dmlsyndicate（这是早期 NFT alpha 合作联盟的 DAO 号，只公布合作项目，并在 Discord 发白名单抽奖，自身不发行资产，因此列为观察）, @Kyotoplacet0p（该账号由聪明号追踪发现，自称「{Genesis}」，但内容过于隐晦，没有官网，也没有可验证的参与方式，因此先列为观察）
- reject (5): @Prius633372（这是个人 NFT 收藏/合作经理号，主要晒自己的持仓和交易，并不是项目官号）, @0xKnownxd（这是 NFT 内容写手/交易 KOL 的个人号，只评论他人的 mint，自己不发币）, @goblinverse（该账号是空号，0 推文、0 粉丝、无简介，也没有任何可参与的线索）, @just_zazi（这是个人生活/杂谈号，只发日常和 spotify 内容，仅顺手申请他人白名单，非项目方）, @saprmarks（Anthropic 的安全研究员，内容是 AI 治理/安全论文讨论，与加密打新无关）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3209)：ufNext=2531, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['Elysium']
