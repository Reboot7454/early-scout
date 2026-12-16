# RESULT R3058

- 时间：2026-12-16 20:29 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 147（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 58）
- GetXAPI: balance_total 149.361 -> 149.198 | spendUsdEst≈0.1450
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1215 -> 1265 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=84 nonNft=75 | keywordSentToDs=24 | nonKwSentToDs=5 (probed=57)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=9 | dsFallback=false
- docsSynced: true (candidates=410, bytes=2870011)

## 新收录 (2 张)

- krampusklub｜Krampus Klub｜@krampusklub｜打新｜focus:false｜links.x=https://x.com/krampusklub｜官号唯一推文即开放 GTD 白名单，12/23 免费 mint，属极早期且仍可参与的 NFT 打新
- packdigxyz｜Packdig｜@packdigxyz｜挖矿｜focus:false｜links.x=https://x.com/packdigxyz｜官号极早期（tw 3、fwing 7），浏览器 PoW 挖真实 SpaceX 股票代币，练习模式已上线可参与

## 观察 / 拒绝

- watch (4): @metastreamsio（新建官号 0 推文、无任何官方预告，只有官网定位，暂列观察。）, @useoffcurve（极早期但为 Solana 固定价买卖工具，无代币/白名单/发售入口，先观察。）, @Greywick_hq（cLTC 已上 Canton 主网、上架与储备页「即将推出」，但属机构资产发行、暂无公开参与入口。）, @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 官号极早期（tw 24、fwing 15），PAWUP 是 DogeOS 生态模块化代币发射台，官号连发多条预告视频，测试网阶段仍可参与）
- reject (23): @smolemaru（个人艺术家号而非项目官号，仅提想在 ink 上做新东西，无项目预告或参与入口。）, @idea6688（个人观察评论号，只发比特币/Ordinals 生态分析，无项目官方预告。）, @linsajiao（个人天使投资人账号，推文为生活时评，无任何项目打新预告。）, @Kora_Protocol（订单簿 V2 已上线、累计交易量 6 亿美元，属已运营交易台而非极早期项目。）, @crypto_ninjas（加密新闻媒体号，仅新闻与标准科普解读，非项目官方推特。）, @MetaDAOProject（2023 年即已上线且发币的 Solana 募资平台，仅平台上在跑新募资，非极早期项目。）, @ekidenfi（Canton 上永续合约台 V2 已上线运营，非极早期且无代币或白名单发售。）, @ModuloFinance（$MOD 已于 6 月上线，又收购 Cansai，属于已在运营的成熟平台，不是极早期打新机会）, @Oneswapcc（已在 Canton 运营的 DEX，SDK 已接入多个钱包，且有机构背书，不符合极早期与仍可参与的门槛）, @Dog_Planet_ERC（2021 年起运营的成熟 NFT、挖矿老项目，多条链上的代币已发行，不符合极早期要求）, @tradecraftfi（已上线运行的多资产流动性协议（18 个资产已上线交易），属于成熟产品，不是极早期）, @nomorelabs（2023 年成立的链上艺术团体，新系列已推迟至明年，当前没有可参与的早期窗口）, @selay_wallet（Canton 钱包产品已上线，并运行多轮积分活动，属于成熟产品，不是极早期打新项目）, @Cantex_io（已在运营的 Canton 交易平台，多个资产已上线交易，属于成熟产品，不是极早期）, @CantonVenues（Canton 交易场所数据聚合/API 工具，已上线运行且可只读查询，属数据基础设施，非极早期可参与的发行项目）, @repponet（Reppo 已有 base 链代币、真实营收与做市回购，产品上线多时，非极早期）, @ZenithFdn（Zenith 为 Canton 上的 EVM/SVM 执行层，属基础设施且测试网已运行，无代币发行或 mint 参与）, @BitSafe_Finance（BitSafe 为 2021 年起的老项目，$CBTC/$BETH/$CHYPE 均已上线流通，非极早期）, @RGB_Bitcoin（RGB 协议资讯/资源聚合与科普号，非自身发行项目，不属打新）, @perptools（PERPTools 为 DEXTools 旗下永续合约 DEX，已上线并运营 Season 2 积分，非极早期）, @useautonomo（Autonomo 已有 $AUTONOMO 代币在 Robinhood 链流通并派发奖池，处于 dev log 第 48 天，非极早期）, @LayerZero_Labs（LayerZero 为已发币(ZRO)的成熟老项目，此号为企业信息号，非极早期新发行）, @caleb_banister（LayerZero 联创个人账号，非项目官方号，内容为日常闲聊）
- 404/失效 (1): @lilykumaS2
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3059)：ufNext=1265, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['Elysium']
