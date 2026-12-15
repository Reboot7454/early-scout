# RESULT R3023

- 时间：2026-12-16 02:28 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 152（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 4、五核心栏 KW 5、Mentions 3 + 候选复核 68）
- GetXAPI: balance_total 12.677 -> 12.513 | spendUsdEst≈0.1500
- smartFollow: {"calls": 18, "newHits": 3, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2582 -> 2632 (kept=50)
- laneReads: {"LayerZero": false, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": false, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": false, "kwCore_Elysium": true}
- keywordPromoted=62 nonNft=57 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=64)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=399, bytes=2844480)

## 新收录 (4 张)

- homos-exchange｜Homos｜@homos_exchange｜GIWA｜focus:false｜links.x=https://x.com/homos_exchange｜这是极早期的 GIWA 测试网 DEX（79 粉丝），官网和 swap 界面都能打开，底层仍为测试网，仍可参与和使用，因此满足两条新收录门槛。
- custosfinance｜Custos Finance｜@custosfinance｜GIWA｜focus:false｜links.x=https://x.com/custosfinance｜这是 GIWA 上的 RWA 交易所，GIWA Sepolia 应用和 Season 1 任务系统正在运行，已有 1.7 万钱包参与，现在仍可参与，因此予以收录。
- ieum-giwa｜IEUM｜@IEUM_GIWA｜GIWA｜focus:false｜links.x=https://x.com/IEUM_GIWA｜这是只有 57 名粉丝的 GIWA GASOK 第三阶段（Stage 3）孵化项目，做韩国的链上托管场景；官网可以访问，仍处在极早期孵化阶段，因此收录，列入观察。
- lntfun｜LNT.FUN｜@lntfun｜台子/Meme｜focus:false｜links.x=https://x.com/lntfun｜极早期多链打新发射台官号（6 粉、仅 2 推，2026-11 建号），已在 BNB/Robinhood/Elysium 开放一键发币与 bonding curve 交易，仍可参与。

## 观察 / 拒绝

- watch (2): @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 这是 DogeOS Chikyū 测试网上的可编程代币发射台，有 @DogeOS 背书，官方账号连续发预告说「ready / going online soon」，仍处在极早期且可以参与；按极早期发射台的规则，予以收录。）, @NeuronsStorm（Quai 生态极早期项目（125 粉/fwing 97），时间线只有钱包安全自测与节日活动，官号未见 mint/开盘预告，留观察待新一轮复核。）
- reject (28): @ManniASF（个人KOL线程号，内容为评论 Velvet 等第三方 AI 算力项目，非项目官号，无自有 mint/预售。）, @Circular_fi（Solana 交易基础设施产品已上线（聚合器排名等产品迭代），无代币/预售/早期参与入口，属基础设施不收。）, @chetaslua（AI 研究者/记者个人号，评测新模型与视频工具，与加密打新无关。）, @attilablenesi（个人号（X 产品侧话题闲聊），无项目、无打新或预售动作。）, @brechio（个人/社区成员号，发布 OMB 与 Fomies NFT 梗图，非项目官号，无早期可参与 mint。）, @hedoescrypto（个人交易/带单类账号，内容为 memecoin 提问互动与交易所返佣链接。）, @ZUBENzetss（Web3 内容/分析师号，转述 Fableborne、HandlesLink、perptools 等第三方项目，非项目官号。）, @0xZerah（个人 meme 交易/收费小群号，内容为喊单与 100x 复盘，非项目官号。）, @TreasureHeroes（Solana 游戏项目且代币已于 12-15 14:00 UTC 上线并发 CA、预售售罄，已非可参与的极早期打新，且属游戏类。）, @plumberBill_（社区个人/角色号（plumbers_wtf 粉丝向），非项目官号，仅有梗视频与社区投稿推广。）, @EkuboProtocol（这是 2023 年起就已在 Starknet 上线运营的成熟 AMM，且已发币，不属于极早期新盘。）, @hollows_nft（Mint 的各阶段（含 Overallocated 的公售）已在 8 月完成，现在不再有可参与的窗口。）, @crypto_ninjas（这是新闻和研究类媒体号，并不是项目官方账号，也没有任何早期的参与入口。）, @vesuxyz（这是成熟的 Starknet 借贷协议，已经上线运营，并经历过预言机事件和资金恢复，不属于极早期项目。）, @OranguNation（这是 2022 年就已存在的个人艺术和 IP 账号，只有作品展示和赠品分发，没有新盘或预售的参与入口。）, @trovesfi（这是 2024 年起就运营的 Starknet BTCFi 金库协议，10 月遭到攻击后部分金库暂停，不属于极早期。）, @keepitKrocco（2025 年即活跃的 meme 角色号，时间线只有日常图文，没有任何 mint 或代币发射预告，不属于极早期打新。）, @hamieverse（已在 Comic Con 发布的成熟 TCG IP（1.4 万粉），游戏与赛事均在运营，属老项目、游戏类，非极早期。）, @Mr0x_01（个人内容或 KOL 号，并非项目官号，围绕 TapeOut 输出教程与观点，且 $BEM 已铸造流通。）, @TokyoFuturo（代币已公开发行并流通（CA 已公布、链上已付 agent 工资），属已上线应用，非极早期可参与打新。）, @baltexio（2025 年建号、发推过万的成熟隐私跨链 swap 产品官号，功能持续上线，非极早期打新。）, @CryptoWax_NxS（比特币区块 NFT 商店+每日行情号，商品长期在售，没有新的 mint 或预售预告，非极早期。）, @GIWA_by_Upbit（GIWA 是 Upbit 支持的 L2 官方基础设施号，主网尚未上线，属于基础设施而非打新候选。）, @QuaiRacingClub（Quai 上 NFT 赛车游戏，444 辆赛车已铸造、游戏与每周赛事均已上线，属游戏类且非极早期。）, @Re7Labs（）, @kurbzi_（）, @MateenMohammed_（）, @iboQuai（）
- 404/失效 (1): @1
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3024)：ufNext=2632, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['Elysium']
