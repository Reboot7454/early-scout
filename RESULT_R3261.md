# RESULT R3261

- 时间：2026-12-21 01:59 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 48（SmartFollow 17、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 0、五核心栏 KW 1、Mentions 0 + 候选复核 20）
- GetXAPI: balance_total 124.167 -> 124.113 | spendUsdEst≈0.0460
- smartFollow: {"calls": 17, "newHits": 0, "errors": 1}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2014 -> 2064 (kept=50)
- laneReads: {"LayerZero": false, "Tape/电路": false, "GIWA": false, "DogeEVM": false, "BTC": false, "Starknet": false, "kwCore_打新": false, "kwCore_挖矿": true, "kwCore_台子/Meme": false, "kwCore_CAS20": false, "kwCore_GO盘": false, "kwCore_Elysium": false}
- keywordPromoted=2 nonNft=2 | keywordSentToDs=2 | nonKwSentToDs=8 (probed=18)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 | dsFallback=false
- docsSynced: true (candidates=386, bytes=2911437)

## 新收录 (1 张)

- apexnetworkapp｜Apex Network｜@ApexNetworkApp｜挖矿｜focus:false｜links.x=https://x.com/ApexNetworkApp｜官号已发布 APXN Devnet 将于 12-25 上线的预告，TG 挖矿仍可免费参与，未正式开盘，符合官号+极早期可参与

## 观察 / 拒绝

- watch (1): @gmi_fun（官号零推文，仅官网定位 Solana 卡牌抽卡游戏；属游戏类且无任何公告，暂列观察）
- reject (8): @ecstacyxyz（线下 Afro House 音乐活动号（免费入场、预约 100→150 人），非加密项目、无代币或发行，仅 Discord 捕获）, @DogOfInk（已发币上线（多周涨幅 176%、已有 Swap/Multisender/Jump 产品），属已上线老项目）, @duckingnator（个人 KOL 号（1 万+推文），内容为行情与段子观点，无自有项目发行）, @SolRanch（Solana Play-to-Earn 游戏，已上线运行多周并持续办赛事/活动，属游戏类不收）, @marksoares（个人号，内容为 AI 开源倡议（affuture.org），无加密发行或打新入口）, @ultimateoba1（25 粉个人号，仅 1 条原创为转发链接、无预告无官网，内容不可核）, @zanarchy15（个人号，内容为参与他人 GTD/WL 与抽奖，无自有项目或发行）, @xlayer（2014 年注册空号，58 粉 0 推文无简介无官网，无任何项目线索）
- 404/失效 (1): @apexnetworkapxn
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3262)：ufNext=2064, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['台子/Meme']
