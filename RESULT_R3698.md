# RESULT R3698

- 时间：2026-12-30 09:16 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 142（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 109.456 -> 109.446 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 1, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2045 -> 2095 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=64 nonNft=62 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=42)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=448, bytes=3061793)

## 新收录 (0 张)

- 无新增收录

## 观察 / 拒绝

- watch (4): @UmbraPrivacy（隐私协议官号，12-30 称「Deposit for Elysium open now」可存，但账号已运营近一年、36k 粉、2158 推，属已上线产品的新模块而非极早期打新，先列观察。）, @ANetworkLLC（移动挖矿起家的 L1 官方号，测试网+CertiK 后量子迁移追踪收录，但已运营 8 个月、wANET 与回购叙事显示代币已流通，是否仍属极早期待核，先观察。）, @luciaprotocol（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 项目官号，Pre-TGE（TGE 定在 2027 Q1），Season 1 空投与 closed beta 现仍可参与，属极早期且可动手的预发项目。）, @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: DogeOS 上模块化代币发射台，官号自述 testnet 已开放、可创建并交易代币，属极早期可参与发射台。）
- reject (30): @Hey_Nahid_（个人KOL点评号，仅评论SonicLabs、termix_ai等项目，无自有发行主体。）, @JosephineOriak_（个人memecoin交易/内容创作者号，只讨论他人项目，非项目官号。）, @cRs727（个人NFT艺术号，仅发1337Skulls风格插画与生活贴，非新项目官号。）, @ParkEarth67（浏览器3D社交游戏PARK Earth，虽极早期但属游戏方向，按新收录门槛不收。）, @yardworktown（AI工人小镇项目代币$YARD已在pump.fun上线交易并付费Dexscreener，属已发币上线。）, @TakesideDotFun（Solana五分钟猜价游戏，$TAKESIDE已开盘并完成首次派奖，属已发币上线且为游戏。）, @PlayMintXYZ（Solana多人游戏发行平台，平台代币已上线且属游戏方向，按门槛不收。）, @GeoApo13（个人号，仅两条看多@peaq的观点帖，无任何发行或参与信息。）, @CryptoSupport7（Web3营销/上所代理机构号，是服务商而非可参与的新项目。）, @_joeharris（纯个人生活号，推文与加密/打新无关。）, @Treggs6（个人KOL号，内容为对发币/回购的评论与替 @Seedplex_io「Launch to Seed」站台，非项目官方号且无自述新发预告。）, @amiasmg（QED Investors 合伙人的个人号，转推为主，无任何项目发行或可参与预告。）, @sentinel_dapper（区块链开发者个人号，虽在推 Fusebox（TapeOut/X Layer）改版上线，但属个人号且为已上线工具，应以官号另议。）, @OnChainGm（已运营的水龙头/跨链任务聚合平台（58 链、DogeOS 测试网 faucet），属成熟工具站而非极早期打新项目。）, @zerdexmarket（$ZDX 已发币并在 Solana 流通（每周销毁、团队回购、巨额抽奖营销），ZDX Hub 主网上线属既有代币配套，非极早期新发行。）, @QEDInvestors（QED Investors 为成熟 fintech 风投机构号，内容为行业报告与观点，无任何加密发行或参与入口。）, @web3lgx（中文个人 KOL 号，主要写 BlonMars 日报与 TapeUP 数据复盘，非项目官号也无自有发行。）, @singularity_bly（个人科普/研究账号，非项目官号，无代币或打新动作。）, @SlateAgent（已在 Elysium 通过 Montra 发射并上线交易，属已发币项目，非极早期未开盘。）, @Bakxys（LayerZero Labs 高管个人号，非项目官号，无打新动作。）, @bitcoin2themars（TapeOut 生态 KOL/个人号，非项目官号，无打新动作。）, @LayerZero_Labs（LayerZero 既有成熟项目官方号，非极早期，且仅发持仓公告。）, @Apurboxr0（TapeOut 生态个人开发者/KOL 号，非项目官号，无打新动作。）, @0xOBSlDlAN（个人加密资讯/行情解读号，非项目官号，无打新动作。）, @BidNFT（TapeOut 生态 NFT 工具个人作者号，非项目官号，无打新动作。）, @Yanagibashi1106（日本媒体记者个人号，非加密项目官号，无打新动作。）, @blakecduncan（Alchemy 工程师个人账号，内容为 AA、以太坊升级等技术观点，无任何项目发行或打新预告。）, @solv_ch（Solv 华语社区账号，代币早已发行上线，属老项目区域社区号，无新打新窗口。）, @LoopScale（Solana 上成熟订单簿借贷协议官号，产品线早已上线运行，无新代币发行或打新预告。）, @HalseyHuth（Moonpay/Paybox 成员的个人账号，内容为 AI 与 x402 话题评论，无项目官号发行预告。）
- 404/失效 (1): @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": "err"}
- 下一轮轮换 (R3699)：ufNext=2095, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['Elysium']
