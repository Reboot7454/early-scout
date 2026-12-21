# RESULT R3274

- 时间：2026-12-21 08:28 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 65（SmartFollow 17、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 0、五核心栏 KW 0、Mentions 2 + 候选复核 30）
- GetXAPI: balance_total 123.266 -> 123.197 | spendUsdEst≈0.0630
- smartFollow: {"calls": 17, "newHits": 1, "errors": 1}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2664 -> 2714 (kept=50)
- laneReads: {"LayerZero": false, "Tape/电路": false, "GIWA": false, "DogeEVM": false, "BTC": false, "Starknet": false, "kwCore_打新": false, "kwCore_挖矿": false, "kwCore_台子/Meme": false, "kwCore_CAS20": false, "kwCore_GO盘": false, "kwCore_Elysium": false}
- keywordPromoted=5 nonNft=3 | keywordSentToDs=5 | nonKwSentToDs=10 (probed=26)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=5 | dsFallback=false
- docsSynced: true (candidates=384, bytes=2910970)

## 新收录 (1 张)

- hypecasinocc｜Hype Casino｜@hypecasinocc｜Elysium 生态｜focus:false｜links.x=https://x.com/hypecasinocc｜官号自营，2026-12 新建、刚在 Elysium 上线并有 @LaunchOnRLZ 早期背书，$30k 赛事 1/1 开跑仍可参与，属极早期可参与项目（链上赌场属性高风险）。

## 观察 / 拒绝

- watch (1): @sightxyz（官号极早期（9推/11粉）且有官网，但$SIGHT已发币并在Dex成交，按「已发币上线不收」本轮不建卡，留观察。）
- reject (13): @austinellismohr（科研/个人号，发布生物神经元逻辑门论文，无代币发行或参与入口。）, @0xDamah（个人KOL/撸毛号，转发他人白名单与邀请码，非项目官号。）, @charge_（创始人个人号，推Prest加密卡/支付基础设施，无发币或铸造参与入口。）, @L0GURT（无bio无官网无项目定位，只发视频/图片与闲聊，无法确认为项目官号。）, @migo5468（个人NFT玩家/社区成员号，只是安利他人项目@Pixelateids，非官号。）, @DamianoNotes（AI内容/变现教学KOL，与加密一级发行无关。）, @gmi_fun（Solana链上卡牌扭蛋游戏，属游戏类且0推文、无任何发行或参与预告。）, @SolRanch（Solana P2E农场游戏且RANCH代币已流通、赛事已办多期，属游戏+已上线。）, @runeworldfun（多人在线像素RPG游戏，已发币并破1000持币、已开服，属游戏+已上线。）, @Numpayapp（项目已上线运营、$NUM 已发币并开启回购销毁，1.5 年前建的成熟项目，不符合极早期门槛。）, @OrdDropz（已运营较久的 Ordinals 发射台/市场（10990 推、2025 年建），非极早期，近期几乎纯转推无新预告。）, @CrawlScan_（代币扫描/持仓分析工具属基础设施，且代币与持币分层已上线，非极早期打新标的。）, @xlayer（0 推文、无简介无官网的空壳号（2014 年建），无法确认是项目官号及任何可参与安排。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3275)：ufNext=2714, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['打新']
