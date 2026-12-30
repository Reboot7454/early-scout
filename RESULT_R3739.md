# RESULT R3739

- 时间：2026-12-31 06:01 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 144（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 108.856 -> 108.848 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 978 -> 1028 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=38 nonNft=34 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=44)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=425, bytes=3034667)

## 新收录 (2 张)

- curve-market｜Curve｜@Curve_Market｜台子/Meme｜focus:false｜links.x=https://x.com/Curve_Market｜2026-12-31 新建的极早期 Solana 发射台官号，可自定义毕业门槛并已接入 Raydium LaunchLab/PumpSwap，仍可参与。
- perpsly-app｜Perpsly｜@perpsly_app｜Elysium 生态｜focus:false｜links.x=https://x.com/perpsly_app｜Elysium 上的杠杆代币发射台官方账号，极早期且 $PLY 今日上线，仍可参与

## 观察 / 拒绝

- watch (4): @caissonone（命中基础设施/Marketplace 规则兜底转 watch | DS原判: X Layer上Uniswap v4发射台，官号极早期且持续发布功能上线，仍可参与）, @HumanBehindArt（官号零推文，仅个人号DannyHongBlog提及，无官号自身预告）, @GIWA_by_Upbit（命中基础设施/Marketplace 规则兜底转 watch | DS原判: Upbit 母公司 Dunamu 的 GIWA 链官方账号，主网未上线、测试网升级进行中，极早期仍可参与）, @Qomswapdex（QOM Chain 原生 DEX 官号，项目极早期但 QSWAP 已发币、LP farm 已开，暂列观察）
- reject (28): @albertbogoraz（个人 NFT 交易/抽奖号，非项目官方号，且无任何可参与的新盘。）, @123_capital（做市/量化机构发布订单簿研究报告，非极早期可参与项目。）, @Bullishboyx（NFT 抽奖/白名单转发型 KOL 号，非项目官方号。）, @farmingdotfun（链上农场 MMO 游戏官号，按规则游戏类不收，且官方自述无代币无空投。）, @airdropfamer_（空投研究类内容创作者，个人 KOL 号，不是项目官方号。）, @TheBlackZedef（个人 NFT 收藏/晒图号，非项目官方且无可参与动作。）, @Theendin_（内容创作者/带货号，主要发他人项目分析与 @prophubpro 推广返佣，非项目官方号。）, @prophubpro（已上线运营的预测市场 Prop Firm 服务号，非极早期打新/发行入口。）, @ncsgy（以太坊基金会研究员个人号，讨论后量子签名与钱包，非项目官方号。）, @Treggs6（个人KOL号，仅评论Launch to Seed与代币观点，非项目官号且无自身可参与打新）, @CHIBESTJP（KOL推广号，转发多个移动挖矿项目并带邀请码，非项目官号）, @luciaprotocol（营销基础设施项目，已发$LCI并启动空投Season 1，非极早期）, @newgodev（个人安全研究员号，发布开源工具与审计内容，非项目官号）, @zksecurityXYZ（加密审计公司号，发布审计与AI安全产品，非打新项目）, @0xTugg（个人开发者号，主要发布pair.fund日常与硬件玩具，非项目官号）, @noir_wallet（隐私钱包已上线v2.3.2并举办黑客松，非极早期可参与打新）, @syntral_（AI agent目录已上线，非加密打新项目）, @ZeroScanNet（LayerZero Zero 链的社区区块浏览器，非项目官号，属基础设施工具，无打新参与入口）, @DannyHongBlog（艺术家个人号，非项目官号，Human Behind Art 官号零推文且无 mint 窗口）, @yeerya（TapeOut 生态个人研究者/KOL 账号，非项目官号）, @mfanyu17（个人加密行情评论 KOL 号，非项目官号）, @TheDAOLabs（SocialMining 平台自 2021 年运营、已发币并稳定发放收益，属老项目非极早期打新）, @giwaalpha（GIWA 生态第三方资讯/情报账号，非项目官号）, @TapeAfeng（TapeOut 社区布道者个人号，非项目官号）, @Fantoumi（已有 $SHIBU 代币与 Doge Puppets NFT 的成熟艺术家项目，仅在 DogeOS 构建 Shibu World dapp，无新 mint/预售窗口，不属极早期打新。）, @TheRaptureHQ（基督教福音传教内容号，通篇末世/耶稣预告，与加密打新无关。）, @NotAMemeSolana（个人 memecoin 喊单号，反复贴现有代币合约地址，非项目官方号，无首发机会。）, @gloamfi（隐私金融协议，支付/薪资产品已上线并推 SDK，属基础设施，无新 mint/预售或空投分发。）
- 404/失效 (2): @TokyoAfterglow_, @DivoraAgent
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3740)：ufNext=1028, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['打新']
