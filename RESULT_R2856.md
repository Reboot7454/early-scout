# RESULT R2856

- 时间：2026-12-12 14:31 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 143（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 5、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 5.365 -> 5.211 | spendUsdEst≈0.1410
- smartFollow: {"calls": 18, "newHits": 1, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 466 -> 516 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": false, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=72 nonNft=65 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=49)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=432, bytes=3043595)

## 新收录 (0 张)

- 无新增收录

## 观察 / 拒绝

- watch (0): 无
- reject (34): @Mcatxmr（代币已在 Stonkfun 上线，属已发币项目，非可参与的预售打新）, @kaleb0147（个人 KOL/主持人账号，多为转推他人项目，非项目官号）, @Hector001X（个人 NFT 爱好者账号，转发他人白名单与应用，非项目官号）, @morenatiyahh（个人艺术家/模特账号，内容与加密打新无关）, @openface_ai（开源 AI 模型档案基础设施，官号明确无公司无代币无产品）, @CalypsoMeme（代币已上线 Solana/pump.fun 并上 DEXScreener，属已发币项目）, @IMDK312（交易/行情 KOL 账号，晒各类小币涨幅，非项目官号）, @ittaia（分布式算法研究者个人号，发密码学科普，非项目官号）, @Graham_008（个人 KOL 账号，讨论他人项目与代币，无自营打新）, @Qepe_OnSol（已公布唯一 CA、代币已发行，属已发币上线项目）, @Stonks_Exchange（官号已公开上线运营，500+ 股票配对资产与 $STONKEX 代币均已发行并跑活动，属已发币上线，非极早期打新。）, @BreathOfEstova（Monad 上的像素 MMORPG，公测 Alpha 已开服且持续更新补丁，属游戏类，不收。）, @BaseStonk（Base 代币化股票发射台，12-12 已宣布「We are live」并发行 $BSTONK，平台已公开上线，不属极早期新盘。）, @playcambria（浏览器 MMO，$RSGP 已于 10-29 上线并在 OpenSea 等交易，游戏与代币双双上线，不收。）, @clanker_world（老牌代币发射器，2024 年至今 5.4 万条推文、3.6 万关注，成熟基础设施非极早期。）, @Dogepay_DRC20（Doge 上 DRC-20 老项目，$DPAY 与 DPAYMARKET 已运行多年（2023 年建号），非极早期。）, @feeldotcash（股票代币化交易平台已上线并获 CB Ventures/Lattice 投资，产品成熟、内容为行情资讯，非极早期。）, @HydrexFi（Base 流动性枢纽与 Hydropump 发射台已运行至第 64 周，属长期运营台子，非极早期。）, @rwaperp（RWA 永续合约平台 12-11 起进入 reduce-only 并暂停入金与新开仓，产品收缩期，非打新标的。）, @yieldseekerxyz（链上收益代理产品已上线 Watchtower/Borrow 等模块，属成熟 DeFi 工具，无新发行。）, @brailmarket（已在药球Base上线预测产品并发行BMT代币，非极早期可参与新盘。）, @LayerZero_Labs（LayerZero官方账号，ZRO已上线，老牌基础设施非新打新。）, @asyncswap（$ASWAP已上线、预审计完成、应用live，已发币非极早期。）, @caleb_banister（LayerZero联创个人账号，非项目打新标的。）, @AlienBaseDEX（2023年老牌Base DEX，代币esALB已久，非新盘。）, @arilitan（LayerZero前COO个人账号，非打新项目。）, @StoxCredit（已发币(STOXCREDIT)、永续已上线，非极早期可参与新盘。）, @amiasmg（QED投资人个人账号，非项目打新标的。）, @agentSTAQ（$STAQ已发币、产品live并开源，非极早期新盘。）, @QEDInvestors（老牌VC机构账号，非打新项目。）, @orvyn_io（官号已于 12-08 在 Base 发币上线并发 CA，属已上线项目，不是仍可参与的极早期窗口。）, @Bakxys（LayerZero Labs CBO 的个人号，非项目官号，且无 mint/参与入口。）, @pipo_stocks（已在运营的 Pre-IPO RWA 平台官号，只发资讯解读，无 mint/预售等极早期可参与信号。）, @blakecduncan（Alchemy 工程师个人号，讨论后量子签名等行业话题，非项目官号且无打新信息。）
- 404/失效 (1): @OfficialOwl_AI
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R2857)：ufNext=516, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['台子/Meme']
