# RESULT R3615

- 时间：2026-12-28 14:15 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 148（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 111.881 -> 111.876 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 1, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1012 -> 1062 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=45 nonNft=44 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=48)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=427, bytes=3019733)

## 新收录 (3 张)

- dogeforgehq｜DogeForge｜@DogeForgeHQ｜DogeEVM｜focus:false｜links.x=https://x.com/DogeForgeHQ｜DogeOS 上官方自述的 Meme 代币发射台+DEX，测试网已上线仍可参与，属极早期官号项目。
- isoliners｜Isoliners｜@isoliners｜打新｜focus:false｜links.x=https://x.com/isoliners｜极早期官号（tw=1、fwing=3）以图片预热 3333 枚以太坊 NFT 定位，仍可参与，按极早期图片预热必收规则收录。
- waterle-mon｜WaterLeMON｜@WaterLe_MON｜打新｜focus:false｜links.x=https://x.com/WaterLe_MON｜Monad 上极早期项目，官号明确 waitlist open、Soon on Monad，仍可参与。

## 观察 / 拒绝

- watch (2): @zeta__network（已运行一年半的挖矿网络，本轮仅大使招募与节日活动，无新开盘或极早期信号，暂列观察。）, @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: DogeOS 上模块化代币发射台（官号），测试网已全面开放可创建和交易代币，极早期仍可参与。）
- reject (29): @BabyZogex（$BABYZOGE 已发币上线并在推特讨论市值与涨幅，属已开盘 Meme 代币，非极早期打新。）, @vellbright（Vellbright 是已公测上线的 Solana 弹射 RPG 游戏，游戏类项目按规则不收。）, @aerholdgame（AERHOLD 是 3D 浮岛城市建造游戏，靠 USDT 举办岛上对战活动，游戏类按规则不收。）, @colonythegame（Colony 是已运行到第 4 赛季的 Solana 放置策略游戏，属游戏且已上线，不收。）, @1206Devisjim（个人生活/足球内容账号，与加密打新无关。）, @orc_id_hq（ORC 是 WebGPU 图形 MMORPG 游戏/游戏基建项目，属游戏类，按规则不收。）, @ace（Aldryn Estacio 是科技/相机评测内容创作者个人号，与加密打新无关。）, @acegiwa（0 推文、无简介、无官网、仅 3 关注，无任何项目定位可建卡。）, @satflow（成熟的比特币 Ordinals 交易/借贷平台，已上线运营多年，非极早期可参与新盘。）, @perceptroncloud（AI 推理云基础设施已运营三年，属基础设施类，非打新标的。）, @extendedapp（主网永续合约 DEX 已上线并已发币 XTEN（空投、回购销毁），非极早期。）, @ord_net（已上线的 Ordinals 链上收藏与拍卖市场，功能成熟运营中，非极早期新盘。）, @Ordinal_io（2023 年成立的 Ordinals 交易市场，最近推文停留在 8 月，已沉寂的老项目。）, @trygamma（2021 年成立的比特币大型发射台与市场，已成熟运营，非极早期。）, @612ceros（加密货币行情与新闻解读类 KOL/媒体号，非项目官方号。）, @lifofifo（个人号（Ord.net 团队成员），非项目官方推特，按规则不收。）, @kingjackson_eth（个人KOL号，内容为日常与转发抽奖，非项目官号。）, @LeverUp_xyz（Monad 上已上线主网的 perp DEX，非极早期。）, @CreatorBitcoin（Ordinals 老项目/个人号，DM 邀请制应用，非极早期打新。）, @rocketmarketsfi（已上线运行的预测收益市场，非极早期打新。）, @trystable（已上线运行的链上抵押贷款协议，非极早期。）, @0txio（Solana 开发者基础设施工具，非打新项目。）, @Sylic_AI（已上线运行的 AI 链上分析平台，非极早期打新。）, @_itzsammy（个人政治言论号，非项目官号。）, @bitcoin2themars（个人 KOL 号，TapeOut 生态宣传，非项目官号。）, @maksimmoon（个人KOL号，内容为$DOGE梗图与回顾帖，所建DOGE MOON游戏已在DogeOS测试网上线，无新打新或预售入口。）, @naimulislam（个人内容创作者/Bybit大使号，每日推广TapeOut、TapeLiquid、$BEM，非项目官号。）, @duckWekLabs（Monad上的鸭子竞速小游戏，官号仅3条推文，只提coming soon和公开测试，没有代币、mint或whitelist机制，属于游戏类，不收录。）, @JITUI_Bnb（个人BNB交易者/KOL号，内容为量子签叙事币的喊单与生活感慨，没有项目官号或任务。）
- 404/失效 (1): @https
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3616)：ufNext=1062, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['挖矿']
