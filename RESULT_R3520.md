# RESULT R3520

- 时间：2026-12-26 14:47 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 148（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 60）
- GetXAPI: balance_total 114.072 -> 114.07 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 3, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2496 -> 2546 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=35 nonNft=34 | keywordSentToDs=20 | nonKwSentToDs=10 (probed=52)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 | dsFallback=false
- docsSynced: true (candidates=415, bytes=2993293)

## 新收录 (2 张)

- goatofalltech｜GOAT｜@goatofalltech｜台子/Meme｜focus:false｜links.x=https://x.com/goatofalltech｜2026-12-26 新建的极早期官号，已有独立官网并连发 21 条预热内容，尚无发币/铸造记录，符合极早期可跟踪条件。
- t-wixie｜Project Ink｜@t_wixie｜打新｜focus:false｜links.x=https://x.com/t_wixie｜账号自述要在 Ink 链建项目，并亲自发布 Project Ink 白名单申请开放链接与文档，属极早期且仍可参与。

## 观察 / 拒绝

- watch (1): @offixialOlawale（个人号转述 @BlockBondETH 的 1/1 免费 mint 与白名单，非项目官方号自行发声，按规则只列 watch 不建卡。）
- reject (27): @UseJellyCard（bio 已挂 pump.fun 合约地址且虚拟卡/JellyTerminal 产品已在运行，属已发币上线项目，按门槛不收。）, @liquidity4yew（老个人号只发日常吐槽内容，无任何项目、代币或铸造预告。）, @astra_hood（Robinhood Chain 上 Astra PFP 已于 7 月完成 mint 并在 OpenSea 上线，现仅剩抽奖与 GM 互动，属已上线老项目。）, @IamVeeraa_（账号只做 AI 工具和羊毛链接的引流推广，并非加密项目官方号，也无打新线索。）, @PumpDotFunGuy（个人娱乐号，仅 9 月一条换头像推文，无项目、代币或铸造预告。）, @maciekmikula（前 DeepMind/xAI 工程师个人号，只谈模型训练与职业动态，无代币或铸造预告。）, @WilliamZhu3541（个人号在做开源 3D 地图 OpenCities 的多人互动更新，无代币、mint 或白名单，不属加密打新。）, @amiasmg（QED 投资合伙人个人号，仅 VC 观点与转推，无任何早期项目或打新预告。）, @QEDInvestors（全球 fintech 风投机构号，内容为行业报告与 IPO 分析，无一手打新机会。）, @Bakxys（LayerZero 首席商务官个人号，ATLAS 已上线，属成熟基础设施无早期额度。）, @LayerZero_Labs（已发币 ZRO 的成熟项目官方号，仅 2 条公告，非极早期新盘。）, @blakecduncan（Alchemy 开发者个人号，谈智能账户与技术观点，无任何一级项目机会。）, @LoopScale（Solana 上已上线运营的借贷协议，产品成熟且非早期，无新发售。）, @HalseyHuth（PayBox/MoonPay 成员个人号，讨论 x402 等既成协议，无早期可参与机会。）, @PayBox（AI Agent 钱包已上架 iOS/Android/桌面并商用，属成熟产品非极早期新盘。）, @kleffew94（x402 共同作者个人号，讨论 agent 交互观点，无早期可参与额度。）, @caleb_banister（LayerZero 联合创始人个人号，内容为零散回复与梗图，无新项目预告。）, @arilitan（LayerZero 前 COO 个人号，推文仅 2 条且无任何项目预告或 mint 信息，非极早期官号。）, @AnubisLayer1（Anubis Chain 主网 4 月已上线、280M 交易/2M 账户，属已上线老项目，非极早期仍可参与阶段。）, @omniriskio（AI 风控/链上数据分析工具号，最后更新为 6 月，属基础设施与行情解读，非发射/打新。）, @J72MeDia（足球集锦剪辑媒体号，与加密无关，非打新项目。）, @ryanzarick（LayerZero 联合创始人个人号，仅技术路线讨论（Post-Quantum/Zero/ATLAS），非项目官号且 ZRO 早已上线。）, @SteakhouseFi（Steakhouse Financial 机构级收益金库，产品已长期运行于 Morpho/Base，属成熟 DeFi 基础设施，无发售窗口。）, @reservoir_xyz（Reservoir 收益金库于 8 月已上线、TVL 2000 万，属已运营产品，非极早期候选。）, @yeerya（TapeOut 生态个人研究者/科普号，日常发布生态简报与观点，非项目官号也无自身发行。）, @Jiajia_OKX（OKX 官方社区大使/品牌经理个人号，内容为直播抽奖与抗量子科普，非项目官号无发行。）, @3d_punk（NFT 艺术家个人号，唯一白名单帖为 10-11 且已结束，属个人作品销售非极早期项目官号。）
- 404/失效 (1): @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3521)：ufNext=2546, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['挖矿']
