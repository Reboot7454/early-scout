# RESULT R3518

- 时间：2026-12-26 13:46 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 148（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 64）
- GetXAPI: balance_total 114.105 -> 114.1 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 1, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2396 -> 2446 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=32 nonNft=31 | keywordSentToDs=22 | nonKwSentToDs=10 (probed=50)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=2 | dsFallback=false
- docsSynced: true (candidates=415, bytes=2992245)

## 新收录 (0 张)

- 无新增收录

## 观察 / 拒绝

- watch (2): @astra_hood（该项目为 Robinhood Chain 上的动漫 PFP NFT，但 mint 已在 8 月完成，现在只做持有者卡片和给其他项目的 giveaway，没有新的 mint 或白名单窗口，因此先列入观察。）, @try2099now（这是 12 月新建的极早期 Solana 项目官号，互动量高，但 $2099 代币及其 CA 已经公布并开始流通，属于已发币；目前只有播客或主网预告，没有新的 mint 或白名单窗口，因此先列入观察。）
- reject (30): @MomentumKevin（他在这主要是谈论 Hyperliquid 交易并点评项目，属于个人交易 KOL 号，不是项目官方账号，也没有仍可参与的 mint 或预售。）, @offixialOlawale（这是个人 NFT 玩家兼 KOL 号，主体内容是转发他人项目的 mint 和 giveaways，BlockBond 也只是他作为签名者代言的项目，不是项目自己的官方账号。）, @IamVeeraa_（这是个人 AI 和 Web3 的流量账号，发布的是免费 AI 工具与 GPT 泄露的引流链接，与加密项目打新无关。）, @PumpDotFunGuy（这是名为 Franklin 的 NASA 工程师个人号，转推占绝大多数，没有项目或打新动作，昵称只是和 pump.fun 撞名。）, @maciekmikula（这是 xAI 和 SpaceX 工程师的个人号，讨论模型训练技术与职业动态，不是项目官方账号，也没有代币或 mint 场景。）, @WilliamZhu3541（这是个人 builder 号，主要发 OpenCities 开源 3D 地图的用户动态，没有代币、没有 mint，也没有白名单。）, @colintluce（这是 Basis Theory 员工的个人生活号，推文是日常闲聊，没有项目、代币或打新信息。）, @Bankruptexe（这是银行网络攻击与数据泄露的新闻播报号，内容是资讯，不是加密项目，也没有发行或 mint 计划。）, @amiasmg（QED 投资合伙人个人号，内容为已投项目访谈与观点，无任何新项目发行或参与入口。）, @QEDInvestors（老牌全球 fintech 风投机构官号，只发行业报告与投资观点，不是可参与的发射项目。）, @Bakxys（LayerZero Labs 高管个人号，ATLAS 已正式上线并发布，属老项目宣发，非极早期可参与。）, @LayerZero_Labs（ZRO 已发币上线多年，官号仅发增持公告，属老项目财库动作，不符合极早期新股两项门槛。）, @blakecduncan（Alchemy 开发者个人号，讨论智能账户、以太坊升级等基础设施话题，无新发行与参与入口。）, @LoopScale（Loopscale 订单簿借贷协议已上线运营并有多个在跑金库，属成熟 DeFi 产品，非极早期发售。）, @HalseyHuth（Moonpay/PayBox 团队个人号，聊 x402 与 AI agent 生态，属个人号不收录且无发行预告。）, @PayBox（AI Agent 钱包产品已上线 iOS/Android/Web 并持续发宣传视频，属成熟产品，官号无任何代币或 mint 预告。）, @kleffew94（x402 白皮书作者个人号，讨论 agent 界面与 OpenAI 工具，属基础设施研究个人号，无发行。）, @caleb_banister（LayerZero Labs 联合创始人个人号，历史内容为闲聊与技术梗图，无任何新发行或参与线索。）, @arilitan（LayerZero 前高管个人号，无项目预告，非打新标的）, @AnubisLayer1（主网已于4月上线并运行280M交易，属已上线老项目）, @omniriskio（AI 风险情报分析工具号，无代币发行或 mint 预告）, @J72MeDia（足球视频剪辑媒体号，与加密打新无关）, @PlayRugnarok（链游项目，游戏类按规则不收）, @ryanzarick（LayerZero 联合创始人个人号，ATLAS/Zero 已上线）, @SteakhouseFi（成熟 DeFi 金库/顾问机构，已上线产品，非极早期）, @reservoir_xyz（金库收益产品已上线数月，TVL 20M，非极早期）, @20778572aq（TapeOut/BEM 生态 KOL 个人号，非项目官号）, @Jiajia_OKX（OKX 官方社区大使/品牌经理个人号，非打新项目）, @bitcoin2themars（个人KOL布道号，推广的 TapeOut/$BEM 已在流通并讨论币价，非极早期未开盘项目官号。）, @3d_punk（个人 NFT 艺术家号，最近一条销售帖停留在 10-11 的 Phase2 白名单，无新预告且非项目官号。）
- 404/失效 (1): @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3519)：ufNext=2446, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['Elysium']
