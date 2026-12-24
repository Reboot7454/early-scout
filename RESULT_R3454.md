# RESULT R3454

- 时间：2026-12-25 05:45 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 158（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 114.906 -> 114.905 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 3, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2313 -> 2363 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=57 nonNft=54 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=58)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=423, bytes=2988591)

## 新收录 (1 张)

- rivvetxyz｜Rivvet｜@Rivvetxyz｜台子/Meme｜focus:false｜links.x=https://x.com/Rivvetxyz｜极早期发射台官号 12-23 首公告将上线 Robinhood Chain，规则锁定，支持者窗口内可撤回 ETH，尚未开盘仍可参与

## 观察 / 拒绝

- watch (1): @SUPERQURVE（刚创建的空官号（0 推文/0 官网/0 关注），无任何预告或可核实信息，先列观察。）
- reject (32): @169Pi_ai（AI 模型/离线推理产品，已在 Product Hunt 与 HF 全量发布，无代币或 mint 环节，非打新。）, @loganallc（个人号（Nockchain 创始人）发的思想长文，仅有「The Hyperfirm」概念，无 mint/发售信息。）, @deepenfi（$DEEPEN 已发币并成交超百万美元、燃烧与 LP 锁仓数据齐全，属已上线项目。）, @glu_sol（个人 LP 日志/印尼语 KOL 号，记录 Meteora DLMM 盈亏，非项目官号。）, @Kurtaku21（NFT 艺术家个人号，旧作 mint 已在 OpenSea 结束且结构出问题，非新发射。）, @Everything_Alt（YouTube 加密内容创作者/KOL 号（@altcoinchaserhq），发的是叙事观点与代币清单。）, @a_barman_（个人号，AskSurplus 为 AI 推理路由产品，属 AI 基础设施，无代币/mint。）, @tomsheffie（Looply（AI 冷邮件销售工具）CTO 个人号，纯 SaaS 推广，非加密打新。）, @favejohn_（纯个人生活推文账号，无任何项目、代币或发射相关线索。）, @amiasmg（QED 风投合伙人个人号，非项目官方号，无任何打新/铸造预告）, @EtchytheAlpaca（Etchy 发射台吉祥物 Meme 币官号，代币已上线交易，非仍可参与的极早期项目）, @QEDInvestors（全球风投机构官方号，发布行业研报，非项目发行方）, @zodl_app（已上线的 Zcash 移动钱包官号，发布版本更新，非早期可参与项目）, @Bakxys（LayerZero Labs CBO 个人号，非项目官方发行账号）, @LayerZero_Labs（LayerZero 官方账号，$ZRO 早已发行，非极早期项目）, @blakecduncan（Alchemy 工程师个人号，讨论智能账户与 AI agent，非项目发行方）, @kaepora（应用密码学家个人号，讨论密码学与 AI 观点，非项目发行账号）, @LoopScale（已上线的 Solana 借贷协议官号，发布产品与收益更新，非早期打新）, @HalseyHuth（Moonpay/Paybox 团队成员个人号，内容为 AI/x402 观点，非项目发行方）, @commonwarexyz（commonware 是已成熟的 Rust 共识/密码学基础设施开源库，官号只发链接、无任何 mint 或早期参与入口，属基础设施不收。）, @PayBox（PayBox 是已上线的 AI Agent 钱包产品（iOS/Android/桌面/Web 全端可用），属已发行基础设施应用，不收。）, @kleffew94（kevin 为 x402 共同作者的创始人个人号，只谈分布式系统与 agent 观点，个人号不收。）, @caleb_banister（LayerZero Labs 联合创始人的个人号，发帖多为简短回复，个人号不收。）, @Dialectic_Group（Dialectic 是加密 VC 机构号，内容为 DeFi Bench 与投研输出，机构/媒体号不收。）, @arilitan（Ari Litan 为前 LayerZero COO 的个人号，转推为主且原创极少，个人号不收。）, @hryhorii77（Greg 为在 Base 上做 afterbookapp 的个人号，内容为个人观点与节庆贴，个人号不收。）, @PairSync（PairSync 是已上线的股票/加密配对交易数据 API 服务，属数据基础设施且非打新，不收。）, @omniriskio（OmniRisk 为 AI 加密风险情报产品，推文是行情/风控经验文案，无任何发行或参与入口，不收。）, @Etch（该 @Etch 是英国 Canterbury 的软件设计工程公司官网号，与 Etchy launchpad 无关，撞名且非加密项目。）, @rooqtrade（已发币上线（$ROOQ 合约公开）并已跑多轮交易赛与销毁，属已上线老项目）, @ryanzarick（LayerZero 联合创始人个人号，谈技术与路线图，非独立项目官号）, @SteakhouseFi（2022 年成立的成熟机构级稳定币金库/顾问团队，无新代币与早期参与机会）
- 404/失效 (3): @marygooneratne, @twinlockfun, @floatd
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3455)：ufNext=2363, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['打新']
