# RESULT R3054

- 时间：2026-12-16 18:30 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 138（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 150.116 -> 149.963 | spendUsdEst≈0.1360
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1015 -> 1065 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=53 nonNft=47 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=43)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=406, bytes=2862807)

## 新收录 (0 张)

- 无新增收录

## 观察 / 拒绝

- watch (5): @smolemaru（该账号是 NFT 和代币创作者的个人号，只是口头说想在 Ink 做全新项目，没有 mint、预售或官网线索。）, @metastreamsio（该账号的品牌新建于 2026-11，推文为 0 条，只有官网和链上金融可编程层定位，没有发行或参与线索，因此只能观察。）, @deriverse_io（该账号是已上线的 Solana 现货和永续 DEX，发布了 SDK 并称还有多条利好，但没有明确的代币发行或参与方式。）, @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: DogeOS 背书的可编程代币发射台官方号，极早期（33 粉、5 条推、测试网）且连续发布产品视频预告，仍可参与。）, @OrdDropz（Ordinals 发射台/市场官方号（有官网+Discord、可即时上架），但近期仅 1 条原创为转发他人 BTC LAND 拍卖，自身无新开盘或 mint 预告，且建号于 2025-11 已非极早期，先列观察下轮重判。）
- reject (29): @getmintmoney（该账号是企业支付业务的官号，发布的内容都是 B2B 支付营销文案，没有代币发行或打新线索。）, @mostrobotic（该账号是 YC S26 的机器人硬件公司，推文只预告线下晚餐会直播，没有加密代币或打新线索。）, @sososazesh（该账号是 Substance 基金 GP 的个人账号，内容是新基金成立与投资观点，不属于打新项目。）, @TobyLevy1014（该账号是 Alumni Ventures 投资人的个人号，内容为创业和融资随笔，与加密打新无关。）, @taoroalin（该账号是个人账号，内容为 AI 安全、政策与图像生成讨论，没有项目发行信息。）, @SeanNotShorn（该账号是 Derive 研究负责人的个人号，内容是期权策略分析，不是独立项目的官号。）, @wifmasreturns（$WIFMAS 已经在 pump.fun 发币上线，目前市值达到 55 万，官号持续拉盘，属于已经发币的旧 meme 回归盘。）, @perptools（DEXTools 旗下永续 DEX 已上线运营并接入 LayerZero ATLAS，属成熟产品非极早期打新。）, @GCMEco（Goal Chain 主网与 GCM 已上线并完成首轮分发，KYC 挖矿进入存量运营阶段，属已发币老项目。）, @MetaDAOProject（MetaDAO 为 Solana 成熟募资平台，GARDEN 已关闭并上线交易、Folio 募资已开始，非极早期新项目。）, @crypto_ninjas（加密新闻媒体号，仅报道 Trump Media、Ledger、Ethena 等资讯，非项目官方推特。）, @LayerZero_Labs（LayerZero 官方机构号，ZRO 已流通、体量成熟，非极早期打新。）, @EvoLinkAi（AI 模型 API 聚合平台，仅上新模型与降价推广，无代币或打新动作，属基础设施类。）, @caleb_banister（LayerZero 联创个人号，内容为日常闲聊图，非项目官方账号。）, @Dog_Planet_ERC（Dog Planet 为 2021 年老项目，DPC/DPS 已在 Base 流通，仅持续 NFT mint 与挖矿，非极早期。）, @CraicCoinSol（$CRAIC 已发币流通，Craic Hub Exchange 已上线运营，属已上线项目且内容为科普式推广。）, @arilitan（LayerZero 前 COO 的个人号，近期仅两条个人言论，没有项目预告，也没有可参与的 mint）, @nomorelabs（2023 年就已在运营的 Ordinals 艺术团体，自称新系列 Comrades of the Hood 延期到明年，当前没有可参与入口）, @amiasmg（QED Investors 合伙人的个人号，推文多为转发和 fintech 观点，没有项目预告）, @QEDInvestors（成熟 fintech 风投机构的官号，内容为研报与播客直播，没有代币发行或打新动作）, @Bakxys（LayerZero Labs CBO 个人号，内容为 ATLAS 上线后的宣传口播，没有极早期可参与动作）, @blakecduncan（Alchemy 工程师个人号，内容为以太坊升级与后量子签名技术讨论，没有项目发行）, @LoopScale（Solana 上的借贷协议已上线且用户量大，近期还因 Hylo 事件主动暂停两个金库，属于成熟项目，并非极早期）, @HalseyHuth（Moonpay、PayBox 员工的个人号，推文为招聘与人脉推荐，没有项目预告）, @PayBox（面向 AI Agent 的钱包与支付产品已在 iOS、Android、Web 全端上线，官号仅有产品宣传与文章，没有预售或 mint）, @omniriskio（AI 风控情报内容号，推文都是观点短句刷屏，没有代币、发行或任何可参与入口）, @Kinetiq_xyz（Kinetiq 官方号所属项目早已上线（Elysium 已于 11-09 宣布 live），近期仅发 Q4 投资人电话会与品牌内容，非极早期、无仍可参与的新打新入口。）, @Vatosiberis（个人 KOL 喊单号（bio 空、无官网），推文全是 Solana pump 合约与被套地址推荐，不是项目官方推特。）, @ryanzarick（LayerZero Labs 联创兼 CTO 的个人号，ATLAS 与 Zero 均已上线，属个人号+已上线大项目，非新打新标的。）
- 404/失效 (1): @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3055)：ufNext=1065, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['打新']
