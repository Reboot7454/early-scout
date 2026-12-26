# RESULT R3546

- 时间：2026-12-27 03:45 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 147（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 113.402 -> 113.401 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 2, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 679 -> 729 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=37 nonNft=33 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=47)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: flash(thinking=True) empty/unparsed (finish=stop) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=414, bytes=2995307)

## 新收录 (2 张)

- nwosu｜robocapfun｜@_Nwosu_｜台子/Meme｜focus:false｜links.x=https://x.com/_Nwosu_｜官号自述正在构建 Solana 机器人/Physical AI 发射台 robocapfun，属极早期发射台且仍可参与
- getpairfun｜Pair｜@getpairfun｜台子/Meme｜focus:false｜links.x=https://x.com/getpairfun｜极早期自建官网的 Solana 发射台官号（账号创建于 12-27，推文 15 条），产品已上线、任何人可开币，符合极早期仍可参与。

## 观察 / 拒绝

- watch (1): @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: DogeOS 生态极早期发币基建官号（创建于 11-11，tw 82、fwing 20），测试网已全面开放且现在就能建币交易，符合两条门槛。）
- reject (31): @Kore313xo（个人创意/造型师账号，无任何加密项目或打新内容）, @dawidbogusz0（波兰股票/投资个人号，无加密打新项目）, @0xLurpis（个人 KOL/从业者账号，内容为行业评论，无自有打新项目）, @NFTNovaHQ（NFT 合作/CM 个人号，内容为 GTD 抽奖与转推，非项目官号）, @pyopyopyo410（个人艺术/NFT 角色号，无打新或发射台项目）, @IQIM_Caltech（加州理工量子研究所学术账号，与加密打新无关）, @JQInews（马里兰大学/NIST 量子研究所新闻号，与加密打新无关）, @KayonNew19（NFT 研究员个人号，内容为参与他人 mint 与邀请链接，非项目官号）, @Hey_Nahid_（内容创作者/KOL 账号，无自有打新项目）, @amiasmg（QED 投资人的个人号，只发 fintech/AI 评论，没有项目官方预告，也没有可参与的新发行。）, @firstholder_eth（这是自动抢先 mint 免费 NFT 的服务账号，靠捐赠 gas 驱动；它不是待参与的新发行项目，早已长期运行（mint 日志超过 980 万条）。）, @QEDInvestors（这是 fintech 风投机构官号，只发行业研报和 IPO 分析，没有加密新发行或早期参与机会。）, @Bakxys（LayerZero Labs CBO 个人号，谈论 ATLAS 已上线等既有产品，并非新发行项目官号。）, @lakzonevn（这是第三方 mint 日历和 alpha 聚合群号，只转述他人项目的每日 mint 列表；它不是项目自己的官号，没有自建新卡的基础。）, @ApexRisingio（$APEX 已上线多年、多链 DEX/Perps/Lend 堆栈齐全（2024 年起运营，8000+ 推文），不属于极早期可参与项目。）, @LayerZero_Labs（LayerZero 已是成熟主网跨链协议主体，该号仅 2 条推文谈 ZRO 增持，无早期新发行；且非主官号。）, @blakecduncan（Alchemy 开发者个人号，只发智能账户、量子安全技术讨论，无项目新发行。）, @LoopScale（其 Solana 订单簿借贷协议已上线多年并运营多个收益金库，因此不属于极早期、仍可参与的打新项目。）, @HalseyHuth（这是个人账号，并非项目官方账号；其内容多为 AI/x402 观点和求职推荐，没有打新线索。）, @PayBox（AI Agent 钱包已在 iOS、Android 和桌面端正式上线，属于成熟产品，不属于极早期项目。）, @kleffew94（这是个人账号，发帖内容为 x402 与 Agent 接口观点，未发现任何未开盘的早期产品或代币。）, @caleb_banister（这是 LayerZero 联合创始人的个人账号，推文多为短句与表情，不属于早期新项目的官方账号。）, @arilitan（这是前 LayerZero 高管的个人账号，仅 2 条原创且无项目预告，不是官方账号。）, @omniriskio（仅发布 AI 风险情报和行情格言，没有代币发行或可参与入口，属于分析工具类而非打新。）, @mboilyETH（这是个人 Bitcoin 生成艺术家账号，DMT-CENT 已进入二级拍卖与开箱阶段，属于已发行老项目。）, @Arietoshi（这是 Ordinals 艺术家兼项目方，Ordskul、DigiGolds 已发行并进行赠品活动，并非极早期未开盘项目。）, @Debot_Official（这是成熟链上交易工具官方账号（5000+ 推、1.8 万关注），只是集成了 Vect 发射台，并非该项目的早期发行方。）, @YuvalRooz（Digital Asset/Canton Network 已成熟运营的机构级公链负责人个人号，非极早期未开盘新项目，也无 mint/预售可参与。）, @zakk_okx（OKX Wallet/X Layer 高管官号，属已上线大所基础设施与抗量子升级公告，非极早期可参与打新项目。）, @ryanzarick（LayerZero Labs 联创 CTO 个人号，ZRO 与 ATLAS 已上线，属老项目基础设施，非极早期可参与打新。）, @SteakhouseFi（Steakhouse Financial 为机构级稳定币金库/顾问机构，账户成熟且推文是既有金库产品更新，非极早期新项目。）
- 404/失效 (1): @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3547)：ufNext=729, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['台子/Meme']
