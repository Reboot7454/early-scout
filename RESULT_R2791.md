# RESULT R2791

- 时间：2026-12-11 05:07 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 147（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 16.773 -> 16.627 | spendUsdEst≈0.1450
- smartFollow: {"calls": 18, "newHits": 2, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 333 -> 383 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=50 nonNft=45 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=51)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=422, bytes=3358897)

## 新收录 (3 张)

- freaks-io｜Freaks｜@freaks_io｜打新｜focus:false｜links.x=https://x.com/freaks_io｜官号反复确认 Robinhood Chain 上 Free Mint 仍开放、早期挖矿可参与，属极早期官号预告。
- quantumcoinqc｜QuantumCoin｜@QuantumCoinQC｜挖矿｜focus:false｜links.x=https://x.com/QuantumCoinQC｜官方账号自述为独立PoW公链，Telegram挖矿已开放，仍可参与，公测网目标2027年初，属于极早期挖矿项目。
- goldfinfinance｜Goldfin｜@GoldfinFinance｜打新｜focus:false｜links.x=https://x.com/GoldfinFinance｜官号预告即将登陆 Robinhood Chain 且 waitlist 已开放，极早可参与

## 观察 / 拒绝

- watch (2): @hapecorp（有独立官网与 Discord，但官号 0 推文、无任何官方预告，无法确认仍可参与。）, @Tomooze_（官号 0 原创推文仅转推，无任何官方预告或可参与信息，暂列观察。）
- reject (29): @Moeez_o（AI 工具/内容创作者个人号，发 AI 模型与 API 返佣链接，非加密打新项目。）, @studwud（宣传 @playthecrypt 链上游戏 The Crypt，属游戏类，按规则不收。）, @longwoodlabs（Game-fi 工作室（The Heist/Defi Dungeons/Remnants），游戏类老团队，按规则不收。）, @YabThem（个人内容/广告推广号，无项目打新或 mint 信息。）, @wyattlonergan（VanEck Ventures 投资人个人号，发投资动态，非项目方。）, @alexmatthews95（BH Digital Assets 投资人个人号，发投资评论，非项目方。）, @llamaintern（yieldbasis 团队个人号，发协议数据评论，非项目官号打新。）, @wearejpegfrens（已在OpenSea上线的NFT合集，当前仅进行burn拍卖活动，属于非极早期项目。）, @FireblocksHQ（已成熟运营的机构级托管与基础设施公司，属于基础设施类型，并非极早期打新项目。）, @AFSAFETY（美国空军安全中心的官方账号，内容为军事安全宣传，与加密打新无关。）, @HollowedNFT（Robinhood链上的NFT已官方售罄，并在OpenSea进行二级交易，并非极早期项目。）, @flarememecoins（该账户是Flare生态meme币的数据追踪与检查工具，并非可参与的打新或发射项目。）, @Quotrons404（该ERC-404合集已在OpenSea多处成交，并进入交易和挖积分阶段，并非极早期项目。）, @NoosProtocol（NOOS代币与主网已上线并持续运营，含emission和销毁机制，并非极早期项目。）, @DeVinci__Bot（该账户是Elysium、Robinhood、Solana上的喊单机器人与数据工具，并非可参与的打新项目。）, @medialane_io（Starknet上已运营的NFT市场与创作者发射台，mint功能已上线，并非极早期打新。）, @WolverinuRH（代币已上线并公布CA，Brawl Street游戏与发射台属已发币项目，非极早期打新。）, @baltexio（成熟隐私跨链兑换产品已运营，非极早期打新项目。）, @crossfundxyz（已运行跨链DeFi协议且已有CFPX代币与燃烧机制，非极早期。）, @xmaquina（成熟机器人DAO，RCM为受限制证券化票据发行，非极早期加密打新。）, @artificiallyinu（$AI meme代币已上线并绑定NVDA，属已发币非极早期。）, @PHOENIXTRADE（Solana成熟永续DEX已在beta运行，非极早期打新。）, @RamsesExchange（成熟多链DEX已上线运营并公布营收机制，非极早期。）, @perpsiumspace（$PERPSIUM代币已上线并公布CA，perp交易台非打新且已发币。）, @unvault（老牌跨链NFT市场，First Class Frenchie仅为平台mint活动，非极早期新项目。）, @stabledash（媒体访谈节目，采访创始人，非打新项目。）, @DX_VAI_（Web3 KOL 个人号，推文为推广 $BEM/TapeOut，非项目官方号，不属打新）, @longbowlend（Robinhood Chain 借贷协议已上线运营，属 DeFi 基础设施，无打新参与点）, @perptools（已上线大型永续 DEX，粉丝 5.6 万，非极早期打新项目）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R2792)：ufNext=383, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['台子/Meme']
