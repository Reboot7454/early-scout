# RESULT R3588

- 时间：2026-12-28 00:45 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 140（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 112.467 -> 112.464 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 2, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2779 -> 2829 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=66 nonNft=62 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=41)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=400, bytes=2979290)

## 新收录 (4 张)

- mapae-io｜Mapae｜@mapae_io｜GIWA｜focus:false｜links.x=https://x.com/mapae_io｜GIWA GASOK Phase 3 极早期项目(@GIWA_by_Upbit 孵化)，测试网可参与，官号极早期。
- qubitpadbsc｜Qubit｜@Qubitpadbsc｜台子/Meme｜focus:false｜links.x=https://x.com/Qubitpadbsc｜BNB Chain 后量子签名发射台(ML-DSA-44)，极早期官号、仍可参与，符合发射台收录门槛。
- idpad｜IDPAD｜@idpad_｜台子/Meme｜focus:false｜links.x=https://x.com/idpad_｜以太坊身份验证发射台，2026-12-27 新建，极早期且已开放可参与
- xpoolfun｜xpool｜@xpoolfun｜台子/Meme｜focus:false｜links.x=https://x.com/xpoolfun｜X Layer/Solana 池化发射台，2026-12-27 新建，极早期可参与

## 观察 / 拒绝

- watch (1): @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: DogeOS(DogeEVM)生态代币发射台，极早期官号且测试网已开放发币，符合发射台收录门槛。）
- reject (29): @Thornadoxyz（该账号是 Nado 永续合约 DEX 的第三方交易终端，5 月已上线并持续运营，属已上线产品而非极早期发行。）, @kaizen_cap（该账号是 2022 年起运营的个人市场观点 KOL，谈股票、AI 与加密仓位，没有项目发行或参与入口。）, @limelight_alp（该账号是面向非洲的 Web3 教育/贡献者社区，内容为节日祝福、活动投稿与项目合作，没有代币或发射计划。）, @Beebs1S（该账号个人艺术/meme 创作者，承接稿件与参加艺术比赛，没有项目实体或发行计划。）, @merijncrypto（该账号是在个人者，主要喊单和发表观点，不是项目官号，也没有 mint 或参与机制。）, @0xArkane（该账号是 X 增长教学/教程类账号，售卖和分享涨粉内容策略，与加密打新无关。）, @Lies88888（该账号是中文内容分析 KOL，评论 TermiX、Primus 等已上线项目，没有新项目发行或参与入口。）, @ordrtrade（$ORDR 已发币并在 Titan Exchange 上线，属已上线项目，不符合极早期新收录标准。）, @kemkhoa（该账号是 ligma 联合创始人的个人号，内容以个人闲聊和预告片转发为主，不是项目官号。）, @dynolang（该账号是机器人编程语言开源项目，非加密代币发行，没有 mint、白名单或空投参与机制。）, @Ember_CRO（已发币上线(EMBR)、项目 2024 年起运营，测试网为既有产品延伸，非极早期新打新。）, @hypurrworld（3D 社交游戏世界、官网已上线，属游戏类不收。）, @amiasmg（个人/VC 合伙人号，非项目官方号，不收。）, @satflow（Ordinals 借贷/交易市场 2023 年起运营，已上线成熟产品，非极早期。）, @Hyperliquid_ES（西班牙语 Hyperliquid 社区/资讯号，非项目官方号，不收。）, @QEDInvestors（风险投资机构官号，非打新项目，不收。）, @ord_net（Ordinals 收藏/市场已上线运营，非极早期新打新。）, @entropyIO（Hyperliquid 上 pre-IPO 永续交易平台，已融资上线多时，非极早期打新）, @Bakxys（LayerZero CBO 个人号，非项目官方，不收录）, @Ordinal_io（2023 年老牌 Ordinals 市场，已成熟运营，非极早期）, @LayerZero_Labs（LayerZero 官方号，ZRO 已发行老项目，非极早期）, @trygamma（Gamma.io 为 Trust Machines 旗下成熟 BTC 平台，非极早期）, @Outcomexyz（Hyperliquid 预测市场 dapp，已成熟运营并有 Season 2，非极早期）, @612ceros（BTC 行情新闻/联盟 KOL 号，非发射项目）, @Borsa_HL（Borsa 为成熟 Hyperliquid 交易终端，已运营 24 周积分，非极早期）, @blakecduncan（这是个人工程师账号（@alchemy），讨论智能账户与以太坊基建，并非项目方官方号，也不处于发行或可参与阶段。）, @asxn_r（这是研究型数据机构 ASXN（发行研究与验证节点），只做 Hyperliquid 年报、收入等资讯，不是仍可参与的新项目。）, @HLglobal_（这是 Hyperliquid 社区媒体/活动号（HL Radio、访谈），内容为访谈与行情讨论，非早期项目发行。）, @B33Fbanks（这是 HYPERMEAT 播客主持人个人号（HLMedia 联合创始人），以抽卡与赞助口播为主，非项目官方号。）
- 404/失效 (1): @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3589)：ufNext=2829, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['Elysium']
