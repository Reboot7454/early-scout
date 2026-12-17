# RESULT R3123

- 时间：2026-12-18 04:59 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 130（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 54）
- GetXAPI: balance_total 136.973 -> 136.838 | spendUsdEst≈0.1280
- smartFollow: {"calls": 18, "newHits": 1, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1348 -> 1398 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=26 nonNft=25 | keywordSentToDs=17 | nonKwSentToDs=10 (probed=41)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=7 | dsFallback=false
- docsSynced: true (candidates=431, bytes=2924616)

## 新收录 (0 张)

- 无新增收录

## 观察 / 拒绝

- watch (1): @RippleWRLD（个人号提到Mint Day但关联项目@FluidGenesis官号未发声确认，先列观察不建卡。）
- reject (26): @ReemarhRee（个人 NFT 收藏/KOL 号，只转发他人 mint 清单，非项目官方推特。）, @Hasdot313（个人号/社区 mod，仅做他人项目 FCFS 抽奖，非项目官方推特。）, @FreshAlpha_（KOL 喊单号，推 pump.fun 代币与个人抽奖，非项目官方推特。）, @am_kyrian（个人 NFT 社交号（旧号被封新开），无任何项目或参与入口。）, @AgentBotega（内容为 AI Agent 支付话题评论，无官号预告、无 mint 或可参与入口。）, @StatlyHQ（数据/喊单号，推 $VELOUR、$Miipuvuchi 等已发币代币，非项目官方推特。）, @GrantBradford（Robinhood 客服负责人个人号，全为转推，无自有项目。）, @coopwrenn（创始人个人号（项目官号为 @instaclaws），AI Agent 产品无 mint/代币参与入口。）, @Logan_Onchain（个人测评/拆解号，点评他人产品，非任何项目官方推特。）, @clipsbyaditi（个人播客剪辑号，搬运访谈片段，无项目官方身份。）, @perptools（DEXTools 官方 perp DEX 已上线运行至 Season 2，属已发币运营的成熟台子，非极早期新盘。）, @Divert_Security（网络反侦察安全厂商，发布免费威胁 IP 情报源，与代币打新无关且属基础设施。）, @crypto_ninjas（加密新闻研究媒体号，只做资讯解读，无任何自有代币或打新动作。）, @Dog_Planet_ERC（2021 年起的游戏+NFT+多链代币生态，DP/DPC/DPS 已流通，属老项目且已发币。）, @DogiDrc20（$DOGI 自 2023 年 3 月已发币上线，现处熊市维护期与 DAO 治理，老项目不再收录。）, @EverValueCoin（EVA 已上线流通，每日 Burn Vault 与 Locker 数据播报，属已发币成熟挖矿项目。）, @HypedLaunches（Hyperliquid NFT 市场与发射台已上线运营（已追踪 156 个合集、429 次铸造），非极早期。）, @ApyPulsePro（DeFi 收益率与 TVL 数据播报号，属数据/媒体工具，无自有打新动作。）, @DocumentingPRL（Pearl 生态的第三方内容统计号（非 @prlnet 官号），且挖矿已运行至第 33 周，非极早期。）, @inscribenow_io（2023 年起的 Ordinals 老发射台，近期仅零手续费推广与免费领取提醒，非极早期新盘。）, @xing8047（个人KOL号，仅推广TapeOut游戏拉新（带邀请链接），非项目官号，游戏类不收。）, @TryNoahAI（代币已上线并提交CoinGecko收录，属已发币的AI建站平台，非极早期打新。）, @mempoolsurfer（个人开发者号，发布hyperdrive编译器属基础设施，非官方项目打新号。）, @MaestroBots（老牌交易机器人（5.6万粉、2021年建号），已成熟运营，非极早期项目。）, @EMPEROR158519（个人社区成员号，仅转发讨论TapeOut/BEM实验，官号未做可参与的动作或开盘。）, @xlayer（空壳号：0推文、0关注、无简介，仅watch链指向@tapeupio，无法核验任何项目信息。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3124)：ufNext=1398, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['Elysium']
