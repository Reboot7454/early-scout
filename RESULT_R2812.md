# RESULT R2812

- 时间：2026-12-11 15:37 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 155（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 13.663 -> 13.509 | spendUsdEst≈0.1530
- smartFollow: {"calls": 18, "newHits": 1, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1383 -> 1433 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=51 nonNft=44 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=60)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=417, bytes=3202232)

## 新收录 (3 张)

- giwaquant｜GIWAQUANT｜@giwaquant｜台子/Meme｜focus:false｜links.x=https://x.com/giwaquant｜品牌新官号，Giwa上首个后量子Launchpad，Coming且附视频预告
- layerv-official｜LayerV｜@layerv_official｜打新｜focus:false｜links.x=https://x.com/layerv_official｜官方号Pre-Launch，官网waitlist开放，链上期权极早期
- usegiwadex｜GIWAdex｜@useGIWAdex｜GIWA｜focus:false｜links.x=https://x.com/useGIWAdex｜GIWA网络极早期官方DEX，官号36推仍在密集预告与运营(NFT市场开放、Kiln挑战赛)，仍可参与

## 观察 / 拒绝

- watch (1): @MuseByMonday（Pharos创始人个人号，创作类项目极早期但非项目官号）
- reject (30): @0xUmbreon（Pumpfun交易员个人号，非项目官号，无自有打新项目）, @l_sanXo（KOL喊单已发币$OREY，非项目官号）, @wolovim（EF forkcast个人号，基础设施讨论无打新项目）, @yeetdavidsonn（个人shitpost小号，无项目）, @OffaBean_Sol（$BEANCAT已发币老meme社区号，非早期可参与）, @tradeifyforex（外汇prop firm已运营，非加密早期打新）, @RiserFastBot（RISE链交易机器人已上线且$RISERBOT已发币）, @DiscoveryAlert（ASX矿业/资源股票资讯订阅服务，非加密打新项目）, @ReaperMan78（Reaper代币与NFT已上线，属已发币老项目，非极早期打新）, @AFSAFETY（美国空军安全中心政府官方账号，与加密无关）, @LayerZero_Labs（LayerZero Labs官方，ZRO已发行属基础设施老项目，非极早期）, @BitcoinPuppets（比特币Puppets老NFT社区，仅发艺术图，非极早期新打新）, @caleb_banister（LayerZero联合创始人个人号，非项目官方打新）, @arilitan（个人号(前LayerZero COO)，非项目官方打新）, @amiasmg（QED投资人个人号，非项目官方打新）, @QEDInvestors（QED风投机构号，非可参与打新项目）, @Bakxys（LayerZero 高管个人号，非项目官号，无新打新入口）, @blakecduncan（Alchemy 工程师个人号，内容为 PQ 签名与政策讨论，不是打新项目）, @LoopScale（Solana 借贷协议已上线运营并有代币，属成熟项目而非极早期打新）, @HalseyHuth（PayBox 团队成员个人号，非项目官号，无打新可参与）, @PayBox（面向 AI Agent 的钱包产品已在多端上线，不是极早期打新项目）, @omniriskio（AI 加密风险分析工具，无发币或打新迹象）, @Frogtoshi_（Bitcoin Frogs 创作者个人号，老 NFT 项目，无新 mint 或预售）, @wheretogow（个人交易者账号，只讨论 Elysium 代币，非项目官号也无具体部署公告）, @ryanzarick（LayerZero CTO 个人号，Zero/ATLAS 已上线，非新打新项目）, @OrdDropz（Ordinals 发射台已上线运营并有成交量，非极早期项目，官号近期无新预告）, @SteakhouseFi（成熟机构级DeFi收益/策展协议，产品已上线运营多年，非极早期项目。）, @reservoir_xyz（金库产品已上线运行数月、TVL约20m，属成熟运营项目，非极早期。）, @MaestroBots（2021年起运营的老牌交易机器人，Maestro One已上线，规模成熟非极早期。）, @taiyang555（个人中文KOL号，推广TapeOut/$BEM挖矿，非项目官方号。）
- 404/失效 (1): @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R2813)：ufNext=1433, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['GO盘']
