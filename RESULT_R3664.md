# RESULT R3664

- 时间：2026-12-29 14:46 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 139（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 110.346 -> 110.334 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 1, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 345 -> 395 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=49 nonNft=49 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=39)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=444, bytes=3049029)

## 新收录 (0 张)

- 无新增收录

## 观察 / 拒绝

- watch (3): @runmoney_app（Base 上跑步储蓄应用，官号明确 1/4–1/31 每周 50 USDC 奖池可参与，属极早期但仍无代币/mint，先观察）, @RGB_Pioneers（该号是 RGB on Bitcoin 生态每日资讯聚合号，仅「Recognition first. Rewards may follow」模糊暗示，无具体参与机制，列入观察。）, @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: DogeOS 上模块化代币发射台官号，测试网已全面开放、可用 DOGE 创建和交易代币，仍处极早期且可参与。）
- reject (31): @CyberBu11（个人 NFT 收藏/KOL 号，非项目官号，无打新或发射线索）, @QuestAndTrade（浏览器 RPG 游戏且 $EGGS 已发币并上线交易，属游戏+已上线项目，不收）, @HeyResearch（已发 $HEY 代币并有商业产品（安全审计收费、Robinhood Chain 数据），非极早期打新）, @playlumenfield（免费浏览器像素农场游戏 2.0 已上线，无代币/铸造，游戏类不收）, @farmingfungame（官号自述无代币、无空投，属游戏类，且仅有 1 条原创（Hi!））, @mumpquant（个人体育量化下注/选号账号，与加密打新无关）, @PulverDustin（个人 AI 创业/VC 观点号，无加密发行或极早期参与入口）, @arnavshahh（个人号，Visa 加密实验室分析师，时间线全为转推无原创）, @snbafana（个人 AI 观点号（Harvard），内容为代理与 AI 产品评论，无加密发行）, @UmbraPrivacy（Elysium 标签无测试网/具体部署依据；该号是已上线运营的隐私支付协议，非极早期打新。）, @amiasmg（QED Investors 合伙人个人账号，非项目官号，无打新或参与动作。）, @Oringold_（中文 MEME KOL 个人号，仅分享代币合约地址与叙事，非项目官号。）, @QEDInvestors（传统金融科技投资机构账号，仅发布行业报告与观点，无打新或可参与动作。）, @Bakxys（LayerZero Labs CBO 个人账号，非项目官号。）, @LayerZero_Labs（该号为 LayerZero 官方号，但 ZRO 早已发币上线，属成熟项目，非极早期打新。）, @AuraLayer（$AURA 已正式上线交易，不属于极早期未开盘项目；账号早期推文与当前业务不符，疑似改用途，且浏览量、点赞异常。）, @blakecduncan（Alchemy 工程师个人账号，讨论 AI 与账户抽象技术，非项目官号。）, @LoopScale（Solana 上成熟的订单簿借贷协议，官号已连续运营多年，属于老项目，且无任何新发行或早期参与窗口）, @HalseyHuth（个人 KOL 或创业者账号，主要发布观点内容和转发，不是项目官号的打新信息）, @PayBox（面向 AI Agent 的钱包产品已全面上线，覆盖 iOS、Android、Desktop 和 Web；官号的内容主要是宣传视频和集成，因此属于老项目）, @kleffew94（个人号，内容是表达观点，以及讨论 AI Agent 界面与 x402，不发布项目打新信息）, @HODLonAnubis（$HODL 已发币上线，并宣布市值达到 20M；它属于已运行的老 meme 项目，官号内容只是在维护市值）, @AstraCoreGlobal（AstraCore 钱包和 DEX 在 2023 年即已上线，目前官号内容只是钱包推广和代币合作（如 $CALLDOG 白名单）；它不属于新开盘或新发行）, @Anubis_Labs（Anubis 生态孵化器和资本机构，属于生态基础设施，官号内容是宣传与声明，不是打新项目）, @caleb_banister（LayerZero Labs 联合创始人的个人号，发推极少且多为转发或短句，没有项目打新信息）, @Rocket_Swap_（RocketSwap 兑换与流动性产品（V2/V3 池、TWAP/DCA）已成熟上线，官号的发帖主要是社区互动话题，不属于极早期发行）, @arilitan（个人号，前 LayerZero COO，几乎不原创发推，内容为个人生活与投资人视角，不是项目官号）, @omniriskio（仅发布鲸鱼动向与市场风险评论的分析号，无任何 mint/预售/官号预告，非可参与打新项目。）, @ayn1188（个人号（@gagedotcash 的 CMO），内容为已发行 $GAGE 协议的推广与借贷机制解说，非极早期官号。）, @joshthedoyen（个人创始人号，内容为 builder spotlight、创业感悟与已上线 liq 项目回顾，无早期打新预告。）, @julianstafford（GTM 工作室创始人个人号，内容是营销/增长技巧与工具推广，非项目官号也无任何打新预告。）
- 404/失效 (1): @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3665)：ufNext=395, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['打新']
