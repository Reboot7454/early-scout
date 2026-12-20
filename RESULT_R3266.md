# RESULT R3266

- 时间：2026-12-21 04:29 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 75（SmartFollow 17、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 1、五核心栏 KW 0、Mentions 0 + 候选复核 42）
- GetXAPI: balance_total 123.824 -> 123.744 | spendUsdEst≈0.0730
- smartFollow: {"calls": 17, "newHits": 0, "errors": 1}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2264 -> 2314 (kept=50)
- laneReads: {"LayerZero": false, "Tape/电路": false, "GIWA": false, "DogeEVM": false, "BTC": true, "Starknet": false, "kwCore_打新": false, "kwCore_挖矿": false, "kwCore_台子/Meme": false, "kwCore_CAS20": false, "kwCore_GO盘": false, "kwCore_Elysium": false}
- keywordPromoted=10 nonNft=6 | keywordSentToDs=11 | nonKwSentToDs=10 (probed=33)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=1 | dsFallback=false
- docsSynced: true (candidates=389, bytes=2916636)

## 新收录 (0 张)

- 无新增收录

## 观察 / 拒绝

- watch (1): @bull_and_bean（邀请制社群/alpha群官号，只有合作与邀请开放预告，无自身发行信息，先列观察）
- reject (20): @runeworldfun（多人像素RPG游戏，已上线并达1000持有者，属游戏类不收。）, @Inkintosh（$IKT与Companion NFT已上线交易，属已发币老项目。）, @BiaLos（个人NFT收藏者/KOL号，非项目官号。）, @debotscience（机器人研究平台，属基础设施/研究类，非打新。）, @CryptoClash_ink（Ink链卡牌游戏已发$CLASH并分红，属已上线游戏。）, @marksoares（个人号，讨论AI政策，非项目官号。）, @kobler_official（Bitget EU COO个人号，转发行情新闻，非项目。）, @imagineagi（YC创业公司AI内容代理，已上线，非加密打新。）, @gmi_fun（Solana抽卡游戏，游戏类不收，且无任何推文。）, @SolRanch（Solana P2E农场游戏，已上线运营，游戏类不收。）, @AdamWeitsman（个人藏家/网红账号，发的是转发送礼抽奖，非项目官号，无自身发行）, @OxSimpleFarmer（StonkBrokers创始人个人号，项目已发币上线，账号主营行情观点）, @MrBlack4384（艺术家个人号，the eyes 已进入二级市场，非未开盘极早期项目）, @CminerB0x（空投猎手/KOL个人号，转发他人抽奖白名单，自身无项目）, @369GameStudios（游戏项目且BLIGHT已上线并暂停退款，不属于新收录范围）, @ccshark64（个人号（nworldtech创始人），内容为观点与闲聊，无项目发行）, @hoopaverse（NFT玩家个人号，评论和参与他人项目，非项目官号）, @AcaiWars（MAYC持有者/艺术家个人号，仅帮他人免费mint做推广）, @ClutchMarkets（StonkBrokers项目已发币上线并持续运营，属已上线项目非极早期）, @MegaPunks_BTC（2023年发行的10k Bitcoin Ordinals像素合集的老项目，官号只有迎新、回顾与节日图，没有新mint，也没有预售、waitlist或可参与的极早期机会，不符合新收录两条门槛。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3267)：ufNext=2314, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['台子/Meme']
