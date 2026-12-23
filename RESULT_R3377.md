# RESULT R3377

- 时间：2026-12-23 12:01 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 137（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 116.2 -> 116.199 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1580 -> 1630 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=48 nonNft=47 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=39)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=367, bytes=2893934)

## 新收录 (0 张)

- 无新增收录

## 观察 / 拒绝

- watch (3): @boroboro_roboto（2026-12-14 新建极早期账号（粉 207/关注 45），但时间线 0 条、无官网无简介无项目定位，无法确认是否项目官号或可参与，暂列观察。）, @amihealthapp（2026-10-08 新建极早期官号 + 官网写 Coming soon，但属健康助理类非加密产品，无 mint/候补等可参与路径，列观察待观察。）, @StarkQuanta（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 官方推特处于极早期（32 粉，12 月 8 日建号），已在 Starknet 主网推出无需许可的 NFT 发射台，并开放自有 Genesis NFT（3,333 个，仅用 STRK 支付铸造费用，零托管），仍可参与。）
- reject (31): @DRPC777（个人 KOL/预测分析师账号，时间线以转推和创作比赛视频为主，非项目官号，无 mint/预售/候补入口。）, @PayneLarkin3（内容全为英国政治（Reform UK/Farage）话题，与加密打新无关，也无项目定位。）, @KrakenWalletHQ（Kraken 官方自托管钱包产品号，属成熟机构已上线产品，非极早期、无打新或 mint 参与点。）, @briancheong（个人账号（旧号 2009 年建，9006 条推文），虽在推 AEP 协议但目前无独立项目官号/官网/mint，属个人号序列。）, @chheplo（KissanAI 创始人个人号，内容为农业 AI 模型与农场运营 benchmark，非加密、非极早期打新项目。）, @degentrix（Visa 前沿产品高管个人号，内容为产品管理、关税与 AI 观点评论，非项目官号、无任何发行信息。）, @hdevalence（密码学家/研究者个人号，近期内容为 AI 文本评估与量子传闻辩论，无项目官号定位与发行信息。）, @startdancingai（AI 建站 SaaS 产品号，已上线对外售卖（SEO 人工点评、按 URL 试用），非加密项目、无代币或 mint，不属打新品类。）, @TruePrintSeal（链上研究/情报平台，非打新发射或可参与早期资产，产品2027年才上线）, @hare_xyz（GSR旗下链上信贷/金库产品，已与Aave/Paxos/Chainlink合作上线，非极早期打新）, @ZKGraph（已发币（pump地址）并已上线launchpad，属已上线项目）, @Auto_Router（AI模型路由工具，非加密打新项目）, @Testnetly（测试网任务聚合/教程媒体号，非项目官号）, @heypcbai（AI PCB硬件设计工具，非加密打新项目）, @Rates_Exchange_（利率互换协议已在Base公开上线并有OI，非极早期）, @OndoPerps（Ondo旗下永续合约产品已上线运营，非极早期）, @GoDark（Solana暗池DEX已运营并开放waitlist，非极早期新项目）, @ProprXYZ（prop firm已运营有营收与payouts，非极早期）, @Peplord（该账号是 PulseChain/HEX 行情分析型 KOL，并非项目官方账号，没有新发行或可参与入口。）, @CrusherHODL（该账号是 PulseChain 系 YouTube 区块链分析师个人账号，不是任何项目官方账号。）, @QRLedger（QRL 是 2017 年就已经上线的老链官方账号，早已发币，不属于极早期新盘。）, @bittensor（Bittensor 是早已上线的大型项目，此账号近 20 条内容全是转推、0 条原创。）, @PQabelian（Abelian 是 2022 年成立的量子抗性 L1，$ABEL 已在流通，不是极早期项目。）, @QANplatform（QANplatform 属 2019 年成立的成熟 L1，主网审计只是老项目升级，非极早期新盘。）, @cellframenet（Cellframe 是 2018 年老项目，当前仅发布节点版本更新，无任何新发行。）, @quranium_org（Quranium 是 2024 年已存在的量子安全 L1，代币与主网已在运行，文案全为宣传。）, @dr_pegger（该账号是 PulseChain 宏观分析型个人社区 KOL，并无任何独立项目或新发行。）, @VexicanHexican（该账号是 HEX/PulseChain 社区粉丝号，并非项目官方账号，没有任何新发行信息。）, @zkcodex（这是 2021 年创建的钱包追踪、任务工具类成熟平台，已上线 MCP、Quests、Score，属于基础设施和老项目，并非极早期打新，也没有官号发布的新开盘预告。）, @DeFiTriggs（这是 PulseChain 社区个人 KOL 号（推特名使用个人昵称，推文在推广 pDai、PCOCK、DEX 等已有资产），并非项目官方号，也不是极早期打新项目。）, @yourfriendSOMMI（这是拥有 42.8k 粉丝的加密宏观 KOL 个人号，推文为市场行情评论，不隶属于任何极早期项目官方，也没有新资产预告。）
- 404/失效 (1): @giwa
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3378)：ufNext=1630, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['GO盘']
