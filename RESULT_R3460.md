# RESULT R3460

- 时间：2026-12-25 08:46 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 146（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 114.846 -> 114.842 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2613 -> 2663 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=55 nonNft=53 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=46)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=421, bytes=2986863)

## 新收录 (1 张)

- stonkd-fun｜Stonkd｜@stonkd_fun｜台子/Meme｜focus:false｜links.x=https://x.com/stonkd_fun｜Solana 极早期发射台官号（5 推/23 粉/18 天新号），自述 STONKD launchpad 且以 $STONK 为核心流动性对，仍处极早期可参与阶段

## 观察 / 拒绝

- watch (1): @SUPERQURVE（该账号为新创建的 0 推文空号，没有任何预告或可参与入口，无法确认其项目性质，因此列入观察。）
- reject (32): @deepenfi（Deepen 已发币上线并全面运行（$DEEPEN 成交 $1M、LP 榜单/跨链桥/NFT LP 均已上线），属于已上线项目，因此不满足“仍可参与”的条件。）, @glu_sol（个人 Meteora DLMM 的 LP 盈亏日志账号，并非项目官方账号，且没有发行代币或打新预告。）, @Kurtaku21（这是个人艺术家账号（2017 年老号），NFT mint 已在 OpenSea 结束且结构混乱，因此不是极早期打新。）, @sco8tio（个人开发者账号的内容全为涨粉心得，既没有项目方公告，也没有打新或 mint 信息。）, @JohnDoyleCape（这是传统蜂窝通信/隐私公司 Cape 的创始人个人号，属于非加密项目，且该公司已长期运营。）, @169Pi_ai（这是开源 AI 模型产品公司（Alpie/169Pi），既非加密代币项目，也没有任何打新或参与窗口。）, @loganallc（这是创始人个人号，仅发布「Hyperfirm」概念长文或 PDF，没有代币发行、mint 或参与入口。）, @open_intel_fdn（这是非营利 AI 政策基金会，已明确表示不会发行任何加密货币，并称同名 meme 币为假冒。）, @lesnjakmartin（这是个人品牌营销教练账号，内容全为 Instagram 涨粉和高客单获客案例，与加密打新无关。）, @amiasmg（QED 合伙人个人号，只转推与行业观点，非可参与的打新项目）, @EtchytheAlpaca（Etchy 发射台的吉祥物 meme 号，所绑定代币 10 月已上线并在交易，非极早期新标的）, @blocksboy（TapeOut 生态个人开发者/KOL 号，自建 TapeNode 数据站与黑客松作品，无代币或 mint 可参与）, @QEDInvestors（老牌 fintech 风投机构官号，内容为行业报告与 IPO 评论，无任何打新或参与入口）, @yima2026（中文个人/社群号，内容为 TapeOut 红包庙会与 3D 手办等生态推广，无官方项目发行）, @zodl_app（Zcash 官方血统的成熟移动钱包（2.2 万粉），已上线多年，非极早期打新项目）, @Bakxys（LayerZero Labs CBO 个人号，多为转推与已上线项目 ATLAS 宣传，非可参与打新）, @EMPEROR158519（中文分析/社区个人号，内容为 TapeOut 月报、红包与钱包活动，非官方发行项目）, @LayerZero_Labs（LayerZero 相关机构号，ZRO 早已发币上线属老项目，且内容仅增持公告无参与入口）, @ApexRisingio（已发币 $APEX 且 Lend/Launchpad/NFT Hub/质押库全部上线运营，属已上线老项目，不属极早期。）, @blakecduncan（个人号（Alchemy 开发者），仅技术讨论，无项目官方打新预告。）, @kaepora（密码学学者个人号，内容为研究与评论，无项目官方发行预告。）, @LoopScale（借贷协议已长期上线运营、有真实存款与多方集成，非极早期。）, @HalseyHuth（个人号（Moonpay/PayBox 员工），内容为行业评论，无官方打新预告。）, @commonwarexyz（开源区块链基础设施库官号，属基础设施，按规则不收。）, @PayBox（AI Agent 钱包产品已全端上线并有明确融资与生态合作，属已上线项目而非极早期。）, @kleffew94（个人号（x402 共同作者、前 Coinbase），行业评论为主，无打新预告。）, @caleb_banister（LayerZero 联合创始人个人号，按规则个人号不收，且无新项目打新预告。）, @Dialectic_Group（投资机构官号，内容为研究与 DeFi Bench 活动，非可参与的极早期打新项目。）, @arilitan（前 LayerZero COO 的个人号，原创仅 2 条且均为日常/个人观点，无任何项目官号预告或 mint/预售线索。）, @hryhorii77（个人 builder 号，仅在 bio 与一条推文提到基于 Base 的 afterbook（代币化股票 LP/借贷），无 mint、预售或任何代币发行预告，非官号。）, @PairSync（美股/加密永续配对交易数据 API（MCP+REST）SaaS 工具，无代币发行或打新预告，属行情数据类。）, @omniriskio（AI 加密风险情报/OmniScore 分析工具，内容为风险科普与播报，无 mint、预售或代币发行预告，属基础设施/工具类。）
- 404/失效 (2): @marygooneratne, @twinlockfun
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3461)：ufNext=2663, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['挖矿']
