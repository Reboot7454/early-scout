# RESULT R3053

- 时间：2026-12-16 17:59 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 147（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 150.317 -> 150.156 | spendUsdEst≈0.1450
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 965 -> 1015 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=41 nonNft=38 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=51)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=406, bytes=2862780)

## 新收录 (5 张)

- modusmarket｜Modus｜@ModusMarket｜Elysium 生态｜focus:false｜links.x=https://x.com/ModusMarket｜极早期官方账号（10 条推）称 Beta 测试网已开，并明确 $MODUS 将于 12-17 15:30 UTC 首发，仍可参与
- pepedoom-sol｜$PDOOM (Pepe Doom)｜@PepeDoom_sol｜台子/Meme｜focus:false｜links.x=https://x.com/PepeDoom_sol｜官方账号极早期（15 条推、9 粉），宣称 Pump.fun 公平发射且 CA 仍为 coming soon，仍可参与
- quantiumagent｜Quantium｜@QuantiumAgent｜Elysium 生态｜focus:false｜links.x=https://x.com/QuantiumAgent｜新官方账号产品已上线钱包后量子扫描器，并明确支持 Elysium(99901) 链且预告 PQ Vault soon，仍可参与
- blindsidetools｜Blindside｜@blindsidetools｜Elysium 生态｜focus:false｜links.x=https://x.com/blindsidetools｜官号仅1条推、2粉丝、零关注，12-16 首发视频预告 Elysium 隐私支付协议 $BLIND，称 soon，属极早期且仍可参与
- nebnetworks｜Neural Engine Byte｜@nebnetworks｜挖矿｜focus:false｜links.x=https://x.com/nebnetworks｜官方推特极早期(12月建号、82推、253粉)，PoW 挖矿仍在运行可参与，叙事新颖

## 观察 / 拒绝

- watch (1): @getmintmoney（极早期支付项目官号（10推/10关注+官网+alpha-1），但官号只发支付内容营销，无代币/发射/候补信号，暂列观察。）
- reject (28): @smolemaru（艺术家个人号（3.5万推文、2024年建号），仅闲聊提到 Inkonchain，非项目官号。）, @metastreamsio（官号 0 推文、无任何预告或参与入口，定位链上金融基础设施，不构成打新信号。）, @mostrobotic（YC S26 实体机器人公司，唯一推文为晚宴直播预告，无代币或加密打新线索。）, @sososazesh（风险投资个人号（Substance 基金创始人），不是项目官号。）, @TobyLevy1014（Alumni Ventures 投资人个人号，讨论创业融资，非项目官号。）, @taoroalin（个人 AI 研究者账号（2015 年注册），讨论 AI 安全与政策，非项目官号。）, @SeanNotShorn（Derive 研究负责人个人号，推文为期权观点，非项目官号。）, @deriverse_io（Solana 上已上线的现货/衍生品交易协议（2022 年建号），产品运行中，非极早期打新。）, @wifmasreturns（Solana 上已发币上线（pump 合约已公布、自称 55 万市值），属已上线 meme，非极早期可参与。）, @perptools（DEXTools 官方永续 DEX 已上线运营并在 LayerZero Atlas 上线，属于成熟项目，并非极早期可参与项目）, @vesuxyz（Starknet 上的借贷协议已上线运行，并有预言机事故复盘，属于成熟项目）, @CraicCoinSol（$CRAIC 已发币且交易台已上线运营，属已上线项目而非极早期）, @crypto_ninjas（加密新闻媒体号，非项目官方账号，不属打新对象）, @Dog_Planet_ERC（2021 年成立的老项目，已有 NFT、符文、Base 挖矿代币体系，非极早期）, @EkuboProtocol（Starknet 最大 DEX 已上线多年，功能持续迭代，非极早期项目）, @EvoLinkAi（AI 模型 API 平台，产品已运营并接入大量模型，属基础设施，非加密打新项目）, @nomorelabs（2023 年成立的 Ordinals/链上艺术团体，属成熟老社区，且刚宣布把 Comrades of the Hood 发售推迟到明年，非极早期可参与打新）, @trovesfi（2024 年已上线的 Starknet BTC 收益协议，10-31 刚遭 8.6 BTC 漏洞，属老项目风险事件而非极早期打新）, @Mr0x_01（个人 KOL 号，只替 TapeOut/Nylum 等做推广，非项目官方号，个人号不收）, @baltexio（2025 年已上线的跨链隐私换币产品，Personal 账户已开放，属成熟基础设施，非极早期打新）, @Kinetiq_xyz（4 万+粉的成熟团队官号，Elysium 已上线多月，现只做季度投资者电话会，属老项目/基础设施）, @Re7Labs（2021 年成立、做多链金库管理的成熟 DeFi 团队，金库已在运营，非极早期可参与打新）, @bittensor（已上线多年的大型 AI 挖矿网络，官号仅转推、无任何新发行或参与窗口，属老项目）, @silentguyy66（个人 AI 工具测评/带货式账号，无项目官方身份与发行信息，个人号不收）, @stanleywu84（个人高管账号；虽然新成立 @blockrailHQ，但为 Robinhood Chain 基础设施公司，非代币首发且消息仅本人发布，个人号不收）, @MaxGuruAI（中文信号/KOL 复盘号，主要发已上线代币的喊单与套利心得，非项目官号也无新盘预告）, @Nessadivaaa（尼日利亚法学毕业生个人生活号，仅吐槽求职拒信，与加密打新无关）, @gmharryyy（个人 TapeOut 生态建设者/布道号，讨论 BEM 币价与大会视频，非项目官方号且无新盘可参与动作）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3054)：ufNext=1015, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['Elysium']
