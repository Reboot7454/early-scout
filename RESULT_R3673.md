# RESULT R3673

- 时间：2026-12-29 20:47 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 137（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 109.921 -> 109.911 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 3, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 795 -> 845 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=49 nonNft=48 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=37)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=460, bytes=3071658)

## 新收录 (12 张)

- skrimponink｜Skrimp｜@SkrimpOnInk｜台子/Meme｜focus:false｜links.x=https://x.com/SkrimpOnInk｜Ink 链极早期 meme 官号，已发 CA 且仍可交易参与
- rootleykink｜Rootleyk｜@RootleykINK｜打新｜focus:false｜links.x=https://x.com/RootleykINK｜Ink 链极早期 DN404 项目，官号确认今日 13:00 UTC 上线 Hookit
- atlasofanimals｜Atlas of Animals｜@AtlasOfAnimals｜打新｜focus:false｜links.x=https://x.com/AtlasOfAnimals｜Ink 链极早期 NFT 项目，官号确认 12/31 免费 mint 时间表
- aster-forge｜AsterForge｜@Aster_Forge｜台子/Meme｜focus:false｜links.x=https://x.com/Aster_Forge｜Solana 上的 AI 代理人发射台，有 4 个代理，是测试网演示，官方发布了启动预告和规划，粉丝极少，仍属极早期且可参与，因此收录为发射台类。
- solamiapro｜Solamia｜@solamiapro｜台子/Meme｜focus:false｜links.x=https://x.com/solamiapro｜官号自述 Solamia 已有一个可用的发射台但尚未公开，并持续预告上线；账号规模和历史较短，仍属极早期，可提前关注，故收录为发射台类（尚无钟点）。
- quinxapp｜Quinx｜@QuinxApp｜Tape/电路｜focus:false｜links.x=https://x.com/QuinxApp｜X Layer上采用后量子签名的发射台，附带TapeOut链上电路玩法，$QUINX刚于12月28日上线且平台仍极早期、可参与。
- usecartridge｜Cartridge｜@UseCartridge｜台子/Meme｜focus:false｜links.x=https://x.com/UseCartridge｜Solana发射台，把配套游戏切成69片刻入链上，官号极早期(5条推文)且代币已上线、dev份额锁定，仍可参与。
- voice-launch｜Voice Rooms｜@voice_launch｜台子/Meme｜focus:false｜links.x=https://x.com/voice_launch｜Solana发射台，每个币配语音房，官号极早期(4条推文)并宣布$VOICE今日上线Pumpfun，仍处早期待参与。
- qfun-xlayer｜QFun｜@qfun_xlayer｜台子/Meme｜focus:false｜links.x=https://x.com/qfun_xlayer｜X Layer上使用ML-DSA-65后量子签名的代币发射台，12月28日正式启动，首币已过联合曲线并开源合约，属极早期可参与项目。
- bloodlinefun｜Bloodline｜@BloodlineFun｜台子/Meme｜focus:false｜links.x=https://x.com/BloodlineFun｜官号原创发布 Solana memecoin 发射台预告『Launching soon』，极早期（tw=7、fwing=14）且仍可参与，按官号自发预告收录。
- use-burnova｜Burnova｜@use_burnova｜台子/Meme｜focus:false｜links.x=https://x.com/use_burnova｜官号连续发布『Launching soon/coming to Solana/almost ready』自预告，Solana 发射台极早期仍可参与，按官号预告收录。
- xlayer-meme｜xlayer.meme｜@xlayer_meme｜台子/Meme｜focus:false｜links.x=https://x.com/xlayer_meme｜官号自发 Quantum Cats 免费 mint 预告并确认时间 12-30 17:00 CST，极早期（tw=4、fwing=5）仍可参与，按官号 free mint 预告收录。

## 观察 / 拒绝

- watch (2): @rdotfun（官号零推文，仅 bio 称 Pumpfun 发射台，无任何官号预告）, @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: DogeOS上模块化代币发射台，测试网已全面开放、可创建并交易代币，官号全程自助发布进展，属极早期可参与项目。）
- reject (20): @darshanraju（X 平台创作者个人号，无加密打新项目或代币预告）, @MOSS_Create（AI 视频创作平台，非加密打新/发射台项目）, @muallimin_biri_（个人号，仅一条土耳其语问候，无项目或代币信息）, @m0dest___（老牌 NFT 艺术家个人号，非极早期打新项目）, @Kihicate（官号零原创，仅转推，无项目信息）, @0xKruzz（KOL/创作者号，推广 AI 视频工具，非打新项目）, @CanaryFunds（该账号是已运营多年的美国 ETF 发行机构（$XRPC/$LTCC/$SOLC 等已上市），属于成熟机构，不是极早期打新项目。）, @lookitfun（Solana 行情发现、追踪工具，产品已上线并接入 DexScreener，没有代币发行或打新事件，属于工具类。）, @UmbraPrivacy（该账号是成熟隐私协议，已有 3.6 万粉丝，主网功能持续运行，处于后量子升级期，不是极早期项目。）, @HODLonAnubis（$HODL 已发币上线，市值达 2000 万美元并创 ATH，属于已上线 meme 币而非早期机会。）, @OnChainGm（该账号是已成熟运营的每日打卡、水龙头和跨链桥聚合平台（支持 58 条链），2.8 万粉丝，非极早期项目。）, @AstraCoreGlobal（该账号是 2023 年起运营的钱包和 DEX 基础设施，推文主要宣传第三方 $CALLDOG/$OFT 白名单，自身不是早期打新标的。）, @iamselfagent（该账号是 Kosmo Protocol 团队的 AI 代理布道号，内容都在推广已上线多链发射台，并非项目官号发布新发行或开通参与窗口。）, @hashdex（该账号是 2018 年起运营的大型加密指数 ETF 发行商，推文均为投资者教育、节日问候和产品公告，非极早期项目。）, @Anubis_Labs（2022年成立的AnubisChain孵化器/资本平台，官号以生态宣传与声明为主，非新发/可参与的早期打新。）, @bittensor（Bittensor为主网运行多年的成熟去中心化AI网络，非极早期新发项目。）, @Rocket_Swap_（2023年成立的Anubis生态DEX，官号内容为常规产品运营与节日互动，无新发或早期参与机会。）, @Nominalcoin1（2025年起持续运营的挖矿/任务奖励平台，已多次发币分发与赛事，非极早期新项目。）, @Treggs6（个人KOL账号(前Flash Trade风险负责人)讨论代币设计与项目点评，非项目官号、无自身极早期首发。）, @GemtoolsX（官号已公布 CA 并宣布 token『live on the Xeris launchpad』，属已发币上线项目，不再收录。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3674)：ufNext=845, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['Elysium']
