# RESULT R3595

- 时间：2026-12-28 04:15 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 145（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 112.355 -> 112.344 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 12 -> 62 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=48 nonNft=45 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=45)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=413, bytes=2999797)

## 新收录 (0 张)

- 无新增收录

## 观察 / 拒绝

- watch (1): @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: DogeOS生态极早期发射台，测试网已开放可参与，官号活跃预告）
- reject (33): @metafrenscollab（@Metafrens01 的联名/合作子号，0 推文，非项目主官号且无任何可参与入口。）, @KyleDeWriter（个人 KOL/教程号，推自有预测市场小工具并向付费 TG 引流，非项目官号、无 mint。）, @RavoxNFT（NFT 联名/抽奖号，发的都是别家项目 GTD 白名单，无自有发行。）, @Lucyygemk（个人号，讨论 Web3 游戏与 AI 方法论，无任何项目发行或 mint 入口。）, @Zorvh87（研究/alpha 聚合号，清单里的 free mint 均为他人项目，账号自身无发行。）, @trygrowfun（浏览器游戏已上线，官号明言尚未发币，无 mint/白名单/预售入口；按规则游戏不收。）, @0xStephen_（内容创作者，高频播报第三方 NFT mint，账号自身无项目或发行。）, @Rhoneus（个人闲聊号，无项目、无 mint、无任何可参与信息。）, @kaizen_cap（宏观/股票研究观点号，仅讨论市场结构与个股，无项目发行或 mint。）, @Thornadoxyz（Nado 第三方非托管交易终端，5 月已上线、无代币与 mint；属工具类，且 Nado 积分已结束。）, @ANetworkLLC（移动挖矿项目已运行半年并已发币，属老项目非极早期）, @topblastlol（TON上已上线运行的发射台，非极早期新开盘）, @hypurrworld（Hyperliquid生态3D社交游戏，游戏类不收）, @satflow（已运营的Ordinals借贷交易平台，老项目）, @LuKy_ZeRo（个人号，仅转发GIWA测试网任务，非项目官号）, @tradeonlockin（已上线运营的Telegram社交交易应用，非极早期）, @Hyperliquid_ES（Hyperliquid西班牙语社区媒体号，非项目官号）, @extendedapp（已发币XTEN的perp DEX，老项目）, @ord_net（已运营的Ordinals收藏平台，老项目）, @entropyIO（已上线运营且获 $14M 融资，非极早期仍可参与项目。）, @Ordinal_io（2023 年创建的 Ordinals 市场老项目，已上线运营。）, @trygamma（2021 年 Bitcoin launchpad 老项目，已上线运营。）, @flipwf（发射台已发 $FLP 并 V3 上线多链，非极早期。）, @Outcomexyz（预测市场已上线并运行 Season 2，非极早期。）, @612ceros（个人 KOL 新闻分析号，非项目官方推特。）, @Borsa_HL（Hyperliquid 前端已运营并完成第 24 周积分分发，老项目。）, @asxn_r（研究/验证者基础设施账号，非打新项目官号。）, @HLglobal_（Hyperliquid 媒体与社区账号，非项目官方推特。）, @B33Fbanks（个人主播号，非项目官方推特。）, @NMTD8（本人是Hyperliquid生态KOL，也是已上线Borsa前端的联合创始人；其推文全是生态喊单和既有产品宣传，没有新项目开盘或可参与额度。）, @lifofifo（ord.net（◉RD）Ordinals市场创始人本人，其推文是荷兰式拍卖等已上线功能更新，不是极早期、可参与的新发射。）, @HyperliquidNews（Hyperliquid资讯聚合媒体号，只搬运数据新闻与统计，无项目官号、无早期可参与入口。）, @CreatorBitcoin（个人创作者号，主要宣传需私信邀请的Ordinal展示app与已有Ordinals藏品，属于已上线工具，没有极早期发射或正式mint。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3596)：ufNext=62, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['挖矿']
