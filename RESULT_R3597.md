# RESULT R3597

- 时间：2026-12-28 05:15 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 143（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 112.322 -> 112.32 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 2, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 112 -> 162 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=48 nonNft=45 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=43)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=411, bytes=2998026)

## 新收录 (2 张)

- xenodotcash｜Xeno｜@XenoDotCash｜台子/Meme｜focus:false｜links.x=https://x.com/XenoDotCash｜昨天新建的 X Layer 极早期发射台官号（tw=18），主打 v4 池锁流动性、狙击/费用回流持有者与后量子签名，发射台仍开放任何人发币，符合极早期发射台收录。
- userutchy｜Rutchy｜@UseRutchy｜台子/Meme｜focus:false｜links.x=https://x.com/UseRutchy｜官号当日新建（tw=1，fwing=0）即发布产品上线预告，RUSH 上的 Bitcoin Rune 发射台，一次签名即可发币且仍可参与，属极早期发射台。

## 观察 / 拒绝

- watch (1): @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: DogeOS 生态极早期发射台，测试网已开放可创建/交易代币，仍可参与）
- reject (31): @Ultracosmicy（个人 degen 号，时间线 0 条官号原创（全为转推），无任何项目方预告或可参与的 mint。）, @KingofOrdinal（Ordinals 个人收藏者号，时间线 0 条原创全为转推，非项目官号。）, @trygrowfun（官网与 Discord alpha-1 显示为极早期，但为免费多人沙盒游戏，官号明确称尚未部署代币、无 mint/预售，属游戏类不收。）, @0xStephen_（内容创作者/打新 KOL，帖文均为转述他人项目 mint（Ink、ETH、Base），非项目官号本身。）, @Toonzy（粉丝 11、时间线 0 条原创（3 条转推），bio 仅符号，无任何项目信息与可参与线索。）, @deepfilip（SoundCloud 音乐人/个人号，推文为灵修语录与日常，与代币发行无关。）, @DawnglassOnline（已正式发币上线并公布 CA（含 97% 起步防 snipe 交易税），且为游戏类，属已发币上线不收。）, @Rhoneus（个人言论号（政治、社会、行情杂谈），无项目主体与任何 mint/预售线索。）, @kaizen_cap（投研/宏观评论 KOL（撰文谈市场结构、$ANT、AI 与内存股），非项目官号，无任何发行。）, @Thornadoxyz（面向 @nadoHQ 的网页交易终端，官网 2026-05 已上线可用的成熟工具产品，无 mint/预售/代币发行，属基础设施类不收。）, @hypurrworld（Hyperliquid 生态 3D 社交世界，属游戏/社区项目，非打新发射或可参与早期资产）, @satflow（已上线成熟的 Ordinals 借贷/交易市场，老项目非极早期）, @LuKy_ZeRo（个人号，仅转发 GIWA 测试网挖矿活动，非项目官号）, @ANetworkLLC（手机挖矿项目已运行并推钱包/商标，属老项目基础设施，非极早期打新）, @Hyperliquid_ES（西班牙语 Hyperliquid 社区媒体号，非项目官号）, @extendedapp（已上线 Perp DEX 并已发 XTEN 代币，老项目非极早期）, @ord_net（已上线 Ordinals 交易市场，老项目非极早期）, @ApexRisingio（已发 $APEX 代币的多链 DEX/Perps 老项目，非极早期）, @entropyIO（已上线 Hyperliquid 预测/永续市场并融资，成熟项目非极早期）, @Ordinal_io（Ordinals 收藏市场/平台，2023 年即上线并持续交易，属已运营老项目而非极早期，无任何新预告。）, @trygamma（Gamma.io 为 2021 年成立、Trust Machines 出品的成熟 Bitcoin NFT 平台，非极早期，且推文为周报/支持信息。）, @Outcomexyz（Hyperliquid 上预测市场项目，2.9 万关注、Season 2 已常态化运营，非极早期打新项目。）, @612ceros（加密新闻/KOL 聚合号（自称币安等交易所联盟创作者），只做行情与新闻播报，非项目官号。）, @Borsa_HL（Hyperliquid 前端/终端产品，已运行到 brsPoints 第 24 周，属成熟基础设施而非极早期打新。）, @asxn_r（Hyperliquid 数据研究/验证节点机构的分析号，只做研报与数据播报，非可参与打新项目。）, @HLglobal_（Hyperliquid 生态媒体/访谈号（HL Radio、活动），非项目官号也无打新动作。）, @B33Fbanks（个人 KOL 号（HYPERMEAT 播客主持、HLMedia 联合创始人），属个人/媒体而非项目官号。）, @NMTD8（个人KOL号，仅推广已上线的 Borsa 前端与 Hyperliquid 行情，无新项目/无 mint 或预售可参与。）, @recap_spaces（Twitter Spaces 文字回顾订阅媒体，$5/月付费内容产品，无代币/mint/预售，非打新标的。）, @lifofifo（ord.net 创始人个人号，推广已运营的 Ordinals  marketplace/拍卖功能，非极早期新项目。）, @HyperliquidNews（Hyperliquid 资讯聚合新闻号，纯数据快讯，无项目/无 mint 或预售，非打新标的。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3598)：ufNext=162, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['GO盘']
