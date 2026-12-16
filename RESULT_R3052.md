# RESULT R3052

- 时间：2026-12-16 17:30 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 148（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 150.511 -> 150.347 | spendUsdEst≈0.1460
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 915 -> 965 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=50 nonNft=45 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=53)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=405, bytes=2860665)

## 新收录 (1 张)

- gnotfound404｜GNF (Government Not Found)｜@GnotFound404｜打新｜focus:false｜links.x=https://x.com/GnotFound404｜该账号是官方号，已多次自行发布 Genesis 404「free mint」、404 supply=1616 Leader Packs、Applications open soon 与私域邀请等预告，且项目处于极早期、仍可参与。

## 观察 / 拒绝

- watch (3): @metastreamsio（该账号是新建官方号且有独立官网，但至今 0 条推文、无任何官方预告或参与入口，本身尚未发声，暂列观察，下轮重新判断。）, @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 这是 DogeOS 上极早期的可编程代币发射台，由 @DogeOS 背书，目前处于 Chikyū 测试网阶段；官号推文 23 条、粉丝 33 人，连续发布预告视频，属于仍可参与的早期发射台，因此立即收录。）, @OrdDropz（官号自身几乎只转推，唯一原创是推荐第三方 BTC LAND 拍卖，未见自家发行/预售官宣，暂列观察不建卡。）
- reject (30): @getmintmoney（该账号是伦敦支付公司 MInt 的官方内容号，发布的推文都在介绍商户结算与对账，没有代币、mint 或预售等任何可参与的加密打新线索。）, @smolemaru（该账号是个人艺术家/KOL，已有成熟 NFT 项目 ZaibatsuWagies 与 $TACHI，推文仅为日常闲聊（如一句 ink 空想），个人号不收。）, @mostrobotic（该账号是 YC S26 机器人公司的官号，唯一推文是线下机器人晚宴的直播预告，与加密打新无关（不属于发射台、mint 或预售）。）, @sososazesh（该账号是 Substance Fund 创始合伙人的个人号，内容为新基金成立与投资观点，属于个人号/VC，不符合收录。）, @TobyLevy1014（该账号是 Alumni Ventures 投资人的个人号，推文内容为 AI/安全赛道的投资感悟，非加密项目官号，不符合收录。）, @taoroalin（该账号是个人账号，推文内容为 AI 政策、模型与《三体》绘图等，没有任何加密项目的官方预告或参与入口。）, @SeanNotShorn（该账号是 Derive 研究负责人的个人号，推文围绕 Derive 期权市场分析，已有成熟产品，且个人号不收录。）, @deriverse_io（该账号是 2022 年创建的老项目 Deriverse，已上线 Solana 现货与衍生品并发布 SDK，不属于极早期、仍可参与的发射型项目，且已发币上线。）, @perptools（我已上线并开始运行（DEXTools 官方永续 DEX，持仓和交易功能齐全），属于已发币且已上线的老项目，不符合极早期收录标准。）, @crypto_ninjas（这是加密新闻媒体频道，推文 7.7 万条，只播报新闻，并非项目方，因此不收录。）, @LayerZero_Labs（这是 LayerZero 官方主体账号，项目已经成熟且 ZRO 已发币，不属于极早期可参与项目。）, @EvoLinkAi（这是已商业运营的 AI 模型 API 平台，只做降价、上新推广，无代币，也无打新活动，因此不收。）, @caleb_banister（这是 LayerZero 联合创始人的个人账号，只发布日常闲聊，不是项目官号。）, @Dog_Planet_ERC（这是 2021 年建立的老项目，已在 Base 以及多链运行，DPC、DPS 代币已流通，并有 NFT 与游戏；虽然提到铸造 NFT，但不属于极早期新项目。）, @arilitan（这是前 LayerZero CPO 的个人账号，绝大多数内容为转推，并且没有项目发行信息。）, @nomorelabs（这是 2023 年成立的 Ordinals 艺术团体，已有成熟作品与销售体系；官方宣布把 Comrades of the Hood 的发射推迟到明年，目前没有仍可参与的早期窗口。）, @amiasmg（这是 QED 投资人的个人账号，只讨论金融科技观点，没有项目或代币发行。）, @QEDInvestors（老牌 fintech 风投机构官方号，只做行业观点与投后宣传，非可参与打新项目。）, @Bakxys（LayerZero Labs CBO 个人号，转推为主，属团队成员个人言论非项目官号。）, @blakecduncan（Alchemy 工程师个人号，讨论以太坊升级/后量子签名，非项目官方。）, @LoopScale（已上线并具规模的 Solana 链上信贷协议，且刚遭攻击暂停过金库，属老项目。）, @HalseyHuth（个人号，主要宣传 PayBox 与 @JoinGulfstream 招募，非独立早期项目官号。）, @PayBox（AI agent 钱包产品已上 iOS/Android/Web 正式运营，非早期未开盘项目。）, @omniriskio（泛风险情报内容号，6 月起停更、无官网无发行或参与机制，无打新要素。）, @ryanzarick（LayerZero 联合创始人兼 CTO 个人号，谈 Zero 与后量子路线，ATLAS 已上线。）, @bittensor（Bittensor 成熟网络，官号 20 条全为转推零原创，已上线老项目不适用。）, @SteakhouseFi（成熟链上资管/借贷金库项目，产品早已上线并有机构评级，无任何新发行或早期参与窗口，不属于极早期打新。）, @reservoir_xyz（链上收益金库已上线运营数月（Agua Vault TVL 破 2000 万、10% APY），属已发行成熟产品，非极早期可参与打新。）, @silentguyy66（个人 AI 工具教程/内容号，非任何项目官方账号，无代币、无 mint 或发射计划。）, @stanleywu84（Ankr 联合创始人个人号，内容为个人公司与技术分享，非项目官方打新账号，也未公告任何可参与的 mint/预售。）
- 404/失效 (1): @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3053)：ufNext=965, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['GO盘']
