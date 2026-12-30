# RESULT R3700

- 时间：2026-12-30 10:16 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 146（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 109.415 -> 109.415 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2145 -> 2195 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=66 nonNft=63 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=46)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=450, bytes=3064032)

## 新收录 (0 张)

- 无新增收录

## 观察 / 拒绝

- watch (4): @ParkEarth67（极早期（6 条推、fwing 4、有官网）浏览器 3D 游戏 demo 已上线，并称未来整合社区 memecoin，但当前是游戏类、无具体 mint 信息，暂列观察待发币预告。）, @Primamarkets（刚创建（12-22）、fwing 3、bio 称 Solana 信息市场，但推特 0 条推文且无官网，官号尚未发声，列观察待预告。）, @InkBoundsNft（极早期NFT官号但无任何推文与预告，无法确认可参与，列观察。）, @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: DogeOS生态极早期发射台，官号宣布testnet已开放可参与，属发射台类。）
- reject (30): @cRs727（个人 NFT 艺术家号（2011 年创建，11903 条推），发布 #1337Skulls 作品，非新项目官号、无开盘可参与。）, @yardworktown（已发币上线：pump 合约地址已公布、Dexscreener 已付、AI 已 hatch 上线交易，非未开盘打新。）, @TakesideDotFun（已发币上线（$TAKESIDE CA 公开、DEX 已付、免费池已派奖），且为 18+ 猜价博彩玩法，非极早期打新。）, @PlayMintXYZ（Solana 游戏发射平台，代币 CA 已公开交易 6 天，属游戏/已上线平台，非未开盘打新。）, @PippinwareLLC（游戏开发工具/游戏厂商（Alliance Engine），属游戏与工具类，非打新项目。）, @CryptoSupport7（Web3 营销/募资/上所代理机构（KOL 服务号），非项目官号。）, @_joeharris（个人生活号，推文为日常与旅行，与加密打新无关。）, @iLLAdvRoruko（个人 KOL 号，主要转推/评论 @normiesART 与 Agent NFT，非项目官号。）, @stepmineapp（健康类App已正式上线并已发币生态，非极早期打新，且属健康/基础设施类。）, @Treggs6（个人号，讨论代币经济观点，非项目官号。）, @amiasmg（QED投资人个人号，非项目官号。）, @OnChainGm（已上线多链工具平台，非极早期打新，属基础设施。）, @zerdexmarket（已发币$ZDX并上线主网/质押，老项目非极早期。）, @luciaprotocol（已发币$LCI并开启空投，TGE在Q1 2027，非极早期。）, @QEDInvestors（VC机构号，非项目官号。）, @singularity_bly（个人科普号，非项目官号。）, @ANetworkLLC（该挖矿型 Layer-1 项目已运行近九个月，Anet 代币已在流通、已进入 CertiK 测试网阶段并推出 wANET；它不属于极早期预售或 mint 项目，而是基础设施老项目，因此不收录。）, @SlateAgent（$SLATE 已通过 Montra 在 Elysium 上线，并且可在市场交易；该项目属于已经发行代币并上线的类型，当前只有二级市场买入，没有预售或 mint 窗口。）, @Bakxys（该账号是 LayerZero Labs CBO 的个人号，内容为项目动态和大量转发，既不是可参与的发行方账号，也不是打新标的。）, @LayerZero_Labs（该账号是 LayerZero 官方公司号，ZRO 已经上线，属于成熟项目；该账号只发布关于回购和持仓的公告，没有可参与的早期发行机会。）, @0xOBSlDlAN（该账号是发布宏观和币圈行情的资讯型 KOL 个人号，只做内容回顾和币价点评，没有项目发行，也没有任何可参与的机会。）, @Yanagibashi1106（该账号是日本 NewsPicks 记者、视频节目制作人的个人号，发布日本企业和 GPU 产业报道，与加密打新无关。）, @blakecduncan（该账号是 Alchemy 开发者个人号，主要聊以太坊、账户抽象和后量子升级，并非明确部署 LayerZero，也不是可参与的早期项目。）, @solv_ch（该账号是 Solv 华语社区号，SolvBTC 系列已经上线多年，属于成熟项目；近期还发生约 50 BTC 赎回争议，因此风险较高，不是极早期打新。）, @LoopScale（该账号是 Solana 上已上线的订单簿借贷协议官方号，关注量 3.6 万，属于成熟 DeFi 项目；本轮它只推广已有金库产品，没有早期发行机会。）, @HalseyHuth（该账号是 PayBox、Moonpay 的开发者个人号，内容为 x402 与 AI agent 产品讨论及人脉推荐，没有任何可参与的早期发行或铸造活动。）, @PayBox（AI 代理钱包基础设施项目，产品已在 iOS/Android/桌面多端上线且粉丝 4.5 万，属成熟基础设施而非极早期可参与打新。）, @kleffew94（个人开发者账号（x402 合著者、前 Coinbase AI GTM），非项目官方号，无打新事件。）, @caleb_banister（LayerZero Labs 联合创始人个人号，推文极少且均为闲聊，无任何新发行线索。）, @arilitan（前任 LayerZero COO 的个人号，近两年仅两条原创且与项目发行无关。）
- 404/失效 (2): @giwa, @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3701)：ufNext=2195, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['挖矿']
