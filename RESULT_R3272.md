# RESULT R3272

- 时间：2026-12-21 07:28 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 58（SmartFollow 17、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 0、五核心栏 KW 1、Mentions 1 + 候选复核 28）
- GetXAPI: balance_total 123.397 -> 123.328 | spendUsdEst≈0.0560
- smartFollow: {"calls": 17, "newHits": 1, "errors": 1}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2564 -> 2614 (kept=50)
- laneReads: {"LayerZero": false, "Tape/电路": false, "GIWA": false, "DogeEVM": false, "BTC": false, "Starknet": false, "kwCore_打新": false, "kwCore_挖矿": false, "kwCore_台子/Meme": true, "kwCore_CAS20": false, "kwCore_GO盘": false, "kwCore_Elysium": false}
- keywordPromoted=5 nonNft=3 | keywordSentToDs=4 | nonKwSentToDs=10 (probed=21)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=386, bytes=2913006)

## 新收录 (0 张)

- 无新增收录

## 观察 / 拒绝

- watch (1): @OrdDropz（Ordinals发射台、市场的账号近21条内容中只有1条原创，且未发布自身预告或开盘信息，先列入观察。）
- reject (13): @0xDamah（个人 KOL 号，内容为 meme/二手 allowlist 转发（XENON、SovereignCats、Octopia），并非项目自己的官方推特。）, @charge_（创始人个人号，推广 prest 加密 neobank（已运营产品，无 mint/预售），属已上线金融基础设施，不是极早期打新。）, @L0GURT（纯个人闲聊/表情/图片号，无项目定位、无官网、无任何 mint 或预售预告。）, @migo5468（个人号，仅为第三方 @Pixelateids 站台转发，自身无项目、无官号预告或 mint 入口。）, @kobler_official（Bitget EU COO 个人号，内容为行业新闻与转发，无新项目/预售，属个人号不收。）, @imagineagi（YC F25 AI SaaS 公司，已于 10 月正式上线，非加密打新/发行项目，不属极早期可参与标的。）, @DamianoNotes（AI 内容创作者个人号，只分享工具 playbook 与课程链接，无项目官号身份与发行预告。）, @sightxyz（$SIGHT 已发币上线并 Dex Paid 15k，官号自述 token is live，按门槛「已发币上线仍不收」，不再属极早期可参与。）, @gmi_fun（Solana 卡牌扭蛋游戏（Collector Crypt 分级卡），属游戏不收；官号 0 推文，无任何预告。）, @SolRanch（Solana Play-to-Earn 牧场游戏，已持续运营多期活动与赛事，属游戏类不收。）, @HiddenAlphaXXX（这是聚合空投、测试网信息的KOL频道账号，不是项目自己的官方推特，因此不建新卡。）, @theuselesscoin（这是已发币上线并有独立站点的老 meme 项目，只做玩梗内容，不属极早期。）, @xlayer（零推文、零关注；没有官网，也没有项目定位，无法确认它属于哪个项目官方。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3273)：ufNext=2614, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['GO盘']
