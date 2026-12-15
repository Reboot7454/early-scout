# RESULT R3008

- 时间：2026-12-15 18:59 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 143（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 66）
- GetXAPI: balance_total 16.004 -> 15.828 | spendUsdEst≈0.1410
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1832 -> 1882 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=46 nonNft=42 | keywordSentToDs=24 | nonKwSentToDs=9 (probed=51)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=3 | dsFallback=false
- docsSynced: true (candidates=375, bytes=2810785)

## 新收录 (2 张)

- goldenwhale2026｜Goldenwhale Community｜@goldenwhale2026｜台子/Meme｜focus:false｜links.x=https://x.com/goldenwhale2026｜多链 meme 发射台，官号已宣布 BTC Launchpad 上线，并且明确原生代币尚未部署；它仍处早期、可参与，因此按发射台类别收录。
- satyardbtc｜Satyard｜@satyardbtc｜打新｜focus:false｜links.x=https://x.com/satyardbtc｜今日新建官号、仅 1 条带视频预告推文，明确 Coming soon，尚可参与

## 观察 / 拒绝

- watch (4): @valuedotmarket（全新空壳官号（12-14 建号、0 推文、无简介无官网），暂无任何可判断或可参与信号，列观察。）, @abitzamines（该账号是 KOL 个人号，不是项目官号；其推广的 BloxBroker mint 数日后开放，需要找到 @Bloxbroker 官方账号后再判断是否建卡。）, @1timecash（12-15 新建、0 推文，仅有简介与官网称做后量子支付轨道，尚无可参与信息，暂列观察待其发文。）, @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 这是极早期项目官方号（27 个粉丝、仅 2 条推文、位于 DogeOS 测试网），有独立官网和演示视频，定位为代币发射台，并得到 @DogeOS 背书，仍可参与，因此予以收录。）
- reject (27): @0xpips_（个人账号，15 条时间线全为转推、0 条原创，无项目官网与发行线索，非项目官号。）, @nova_popstar（个人音乐人账号，其 pump.fun 代币已发行上线，属于已发币个人号，不符合极早期可参与标准。）, @havelaw11（交易/空投 KOL 个人号，内容为韩文资讯与行情点评，不是项目官方账号。）, @adam__xyz（创始人个人号（ghost），发观点与招聘内容，无代币/预售/mint 等发行线索。）, @yubotHQ（AI 助手产品官方号，功能迭代密集，但无任何代币、mint 或预售参与线索，属基础设施类产品。）, @explabsai（YC 孵化的开源 AI 网关产品号，内容为模型上线与额度促销，无代币/发行/参与型打新线索。）, @hammerminer（矿机硬件厂商官方号，BC08 等机型已正式发货销售，属成熟硬件产品而非极早期加密新盘。）, @LayerZero_Labs（LayerZero 官方号，但 ZRO 已发币上线，属于成熟基础设施，不符合极早期、仍可参与的收录门槛。）, @EkuboProtocol（Starknet 上的成熟 AMM，产品和代币已运行多年，不是极早期打新机会。）, @crypto_ninjas（加密新闻与研究媒体账号，并非项目官方账号，按规则不收录。）, @circuitxtrade（永续 DEX 已上线并有成交量与代币合约地址，属于已发币的基础设施，并非打新。）, @caleb_banister（LayerZero 联合创始人个人号，并非项目官方号，不收录。）, @arilitan（LayerZero 前高管个人号，并非项目官方号，不收录。）, @PinkBrains_io（DeFi 内容研究媒体号，并非项目官方号，按规则不收录。）, @amiasmg（风投机构 QED 合伙人的个人号，并非项目官方号，不收录。）, @QEDInvestors（老牌全球 fintech 风投机构官号，非项目方、无任何代币或早期参与入口）, @Bakxys（LayerZero Labs CBO 的个人号，不是项目官号，且 LayerZero/ATLAS 已是上线老项目）, @blakecduncan（Alchemy 工程师个人号，讨论后量子签名等话题，非项目官号也无发行计划）, @LoopScale（2021 年即成立的 Solana 借贷协议，已上线运营并经历攻击事件，属老项目）, @HalseyHuth（MoonPay/PayBox 成员的个人号，非项目官号，无早期发行信息）, @PayBox（2024 年成立、已在 iOS/Android/桌面/Web 全端上线的钱包支付产品，非极早期）, @omniriskio（2026-03 创建的 AI 风险情报内容号，无发行/参与入口，属老内容账号）, @ryanzarick（LayerZero 联创兼 CTO 个人号，ATLAS/Zero 已上线，属老项目动态）, @OrdDropz（2025-11 即运营的 Ordinals 发射台/市场，已万余条推文，属成熟平台非极早期）, @perptools（成熟 perp DEX 已上线多时，非极早期，无新代币或 mint 可参与。）, @SteakhouseFi（成熟 DeFi 金库与策展项目，非极早期，无新代币发行或 mint。）, @reservoir_xyz（成熟收益金库协议，已运行多年，非极早期且无新发行或 mint。）
- 404/失效 (1): @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3009)：ufNext=1882, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['Elysium']
