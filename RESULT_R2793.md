# RESULT R2793

- 时间：2026-12-11 06:07 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 149（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 16.485 -> 16.338 | spendUsdEst≈0.1470
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 433 -> 483 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=44 nonNft=40 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=53)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=410, bytes=3305497)

## 新收录 (4 张)

- trust-mode｜trust｜@trust_mode｜台子/Meme｜focus:false｜links.x=https://x.com/trust_mode｜官号今日(12-11)新建、极早期 pump.fun meme，图片预热、粉丝极少，仍可参与，收录。
- launchonhashd｜Hashd｜@LaunchOnHashd｜挖矿｜focus:false｜links.x=https://x.com/LaunchOnHashd｜官号今日新建极早期，自述为浏览器SHA-256 PoW挖矿发射台且仍可参与，按挖矿类收录。
- elysiumfam｜Elysium Family｜@ElysiumFam｜Elysium 生态｜focus:false｜links.x=https://x.com/ElysiumFam｜Elysium 生态官方发射接口，官号活跃且持续发布产品机制，仍处极早期可参与
- ovusdotfun｜Ovus Launchpad｜@Ovusdotfun｜台子/Meme｜focus:false｜links.x=https://x.com/Ovusdotfun｜Solana 反 rug 发射台，官号预告 launching soon 且仍处极早期可参与

## 观察 / 拒绝

- watch (1): @hapecorp（官号0推文、无任何官方预告，仅Discord被捕获，无法确认可参与，列观察。）
- reject (29): @studwud（为链游 The Crypt 创始人个人号，游戏类不收，且无打新可参与信息。）, @Tomooze_（个人号，时间线全为转推，无可确认的极早期项目预告。）, @longwoodlabs（Game-Fi 工作室老项目（Heist/Dungeons/Remnants），游戏不发新且时间线全为转推。）, @YabThem（KOL/推广个人号，主营广告位与个人内容，非打新项目官号。）, @wyattlonergan（VanEck Ventures 投资人个人号，讨论已投项目，非极早期项目官号。）, @alexmatthews95（BH Digital 投资人个人号，内容为投资评论，非极早期项目官号。）, @llamaintern（已上线协议 Yield Basis 团队成员个人号，讨论成熟协议数据，非极早期新项目。）, @coingecko_api（CoinGecko 成熟产品的官方API账号，内容为黑客松与数据，非极早期打新项目。）, @wearejpegfrens（已成体系的JPEG Frens NFT系列，仅做Grail二级拍卖，非极早期新盘。）, @FireblocksHQ（老牌机构级托管基础设施巨头，2019年即存在，非打新项目。）, @HollowedNFT（Robinhood链NFT已售罄并进入二级，非极早期可参与新盘。）, @WolverinuRH（Robinhood链meme+游戏项目，代币已上线且游戏持续更新，非极早期打新。）, @AFSAFETY（美国空军安全中心官方号，与加密打新完全无关。）, @flarememecoins（Flare meme币数据分析/查询工具，属基础设施类非打新项目。）, @Quotrons404（已上线并持续二级交易的ERC-404 NFT合集，非极早期新盘。）, @NoosProtocol（2025年即存在、代币已上线并持续排放的老项目，非极早期打新。）, @EtchytheAlpaca（10月已上线的Solana meme吉祥物号，仅喊单现有代币，非新盘。）, @DeVinci__Bot（规则型喊单机器人/工具号，非项目方打新，不属收录范围）, @medialane_io（Starknet 上 NFT 市场/创作发射台，已上线运营，非极早期打新）, @baltexio（跨链隐私兑换基础设施，已成熟运营，非极早期打新）, @xmaquina（机器人资产 RWA 协议，已发币运营，非极早期打新）, @artificiallyinu（已发币 meme（$AI），Robinhood Chain 老项目，非极早期）, @RamsesExchange（多链 DEX 基础设施，已成熟运营，非极早期打新）, @perpsiumspace（Elysium 上永续交易平台，$PERPSIUM 已 live，非极早期打新）, @Etchy（香港视频娱乐创业者个人号，与加密打新无关）, @stabledash（这是媒体访谈节目账号，采访加密从业者，并非可参与的极早期项目官号。）, @DX_VAI_（个人KOL账号，推广TapeOut等他人项目，非官方项目号。）, @perptools（已上线的成熟永续DEX产品，非极早期可参与项目。）, @EMPEROR158519（加密分析师个人号，转发推广TapeOut/BEM，非官方项目号。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R2794)：ufNext=483, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['Elysium']
