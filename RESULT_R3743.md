# RESULT R3743

- 时间：2026-12-31 08:01 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 147（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 108.763 -> 108.763 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1178 -> 1228 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=40 nonNft=38 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=47)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=419, bytes=3026848)

## 新收录 (2 张)

- qomx-io｜Qom X (QOM Chain)｜@QomX_io｜台子/Meme｜focus:false｜links.x=https://x.com/QomX_io｜这是 QOM Chain 官方账号，提供后量子 L1、DEX 和刚上线的 Quantum Launchpad；该发射台可用每钱包上限参与，仍处极早期且可参与。
- just0utliers｜Just0utliers｜@just0utliers｜打新｜focus:false｜links.x=https://x.com/just0utliers｜官号极早期发布Series 001 Ordinals白名单，仅白名单mint且仍可参与。

## 观察 / 拒绝

- watch (4): @degenscenes（有「coming soon on ethereum」等预告帖，但内容多为 early find 他人 NFT 并代放 GTD 名额，身份像聚合/KOL 号，项目归属未确认，先列观察。）, @caissonone（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 这是 X Layer 上基于 Uniswap v4 的代币发射台和交易终端官方账号，创建于 2026-11-30（fwing 为 6），平台刚上线，仍处于极早期且可参与。）, @luciaprotocol（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 项目处于 TGE 前打新阶段：官方账号的 Season 1 空投仍在进行（至 1 月中），封闭测试开放申请，TGE 定于 2027 年第一季度。）, @noir_wallet（这是隐私多链钱包的官方账号，产品已上线（v2.3.2），但暂无 mint、代币或空投可参与，因此列为观察。）
- reject (28): @123_capital（做市/量化交易机构官号，仅发布订单簿深度周报，无代币、无 mint 或白名单发售，非打新标的。）, @Bullishboyx（个人 NFT 营销/KOL 号，内容为他人项目 giveaway 与增持记录，非项目官号且已运营多年。）, @farmingdotfun（Farming.fun 为 MMO 游戏号，自述无代币无空投无收益承诺，属游戏类，按规则不收。）, @airdropfamer_（个人加密内容创作者/KOL，仅发项目分析与转推，无官方项目身份。）, @TheBlackZedef（个人 NFT 收藏号（2013 老号），内容为 meme 竞赛与收藏展示，非项目官号。）, @Theendin_（个人 KOL/推广号，内容为给予第三方项目 giveaway 与 DeFi 点评，非官方项目号。）, @prophubpro（Prop Hub 为预测市场付费挑战平台（prop firm），产品已上线运营，无代币/mint，非打新或发射台。）, @zacodil（个人研究者号（前 NEAR 核心、现 @out_layer 建设者），内容为 Bittensor 被黑事件分析，非项目官号。）, @arminbuilds（个人号（OpenAI ChatGPT/Grove 相关），内容与加密打新完全无关。）, @interlinkAg（该项目大使的个人账号并非项目官方账号，$ITLG 已发币上线并进入质押和开放主网筹备阶段，不符合新收录门槛。）, @Treggs6（个人账号，内容是点评 Launch to Seed 与行业观点，无官方 mint、预售或开盘信息。）, @0xmehmeth（个人账号，仅有一条原创，即 flipmoney 等待名单排名；没有项目官方信息，也不存在可参与的打新机会。）, @newgodev（个人安全研究员，发布开源工具并日常吐槽；没有项目官方信息，也不存在 mint 或空投。）, @zksecurityXYZ（加密审计和安全公司官方账号，发布 zkao、VLean 等研究成果；属于基础设施或服务商，没有打新或代币动作。）, @0xTugg（个人账号，日常内容围绕 @pairdotfund 以及玩梗提问，没有官方的 mint、预售或开盘信息。）, @syntral_（AI Agent目录产品已上线，属基础设施应用，无代币发行或打新参与点。）, @AnubisLayer1（主网2026年4月已上线，链上交易与DEX量成熟，属老项目。）, @ZeroScanNet（LayerZero Zero链社区浏览器，属基础设施，且非代币首发。）, @mfanyu17（个人行情KOL账号，非项目官方号，无打新动作。）, @Qomswapdex（QOM Chain原生DEX已主网上线并有TVL与 farms，属基础设施/已上线DeFi。）, @gloamfi（隐私支付产品已上线并发布白皮书，属已运行DeFi产品，非打新。）, @KrwqCash（KRWQ稳定币2025年10月已发行，进入机构FX与年度回顾阶段，非极早期。）, @bitcoin2themars（个人KOL账号，主要推广TapeOut社区，非项目官方号。）, @Fantoumi（个人艺术家账号，已有$SHIBU代币，项目偏老，非极早期打新。）, @EMPEROR158519（个人/社区内容号（bio「Crypto Analysts」），发 TapeOut 短片与 TapeTape 介绍，非项目官方推特、无自身发行可参与。）, @0x0Oda（75 粉的链上研究型个人 KOL，只做 Starknet/Sky 等第三方项目数据分析，无项目官号与打新动作。）, @TheAntAcademy（2022 年开的 NFT 教育/数据分析大号（14.5 万推），主内容点评第三方 NFT，$TAA 已发币上线、持币 441 人，非极早期未开盘项目官号。）, @Chinedux8ia（尼日利亚 Enugu 本地社媒/个人号，只谈地方财富与房产话题，无任何加密项目或打新内容。）
- 404/失效 (2): @TokyoAfterglow_, @DivoraAgent
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3744)：ufNext=1228, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['Elysium']
