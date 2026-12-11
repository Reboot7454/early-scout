# RESULT R2808

- 时间：2026-12-11 13:37 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 150（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 14.265 -> 14.116 | spendUsdEst≈0.1480
- smartFollow: {"calls": 18, "newHits": 8, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1183 -> 1233 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=54 nonNft=47 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=55)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=409, bytes=3213467)

## 新收录 (1 张)

- retaincountxyz｜retain｜@retaincountxyz｜Elysium 生态｜focus:false｜links.x=https://x.com/retaincountxyz｜2026-12-06建立的Elysium极早期官方借贷协议官号，$RETAIN已部署且仍可参与。

## 观察 / 拒绝

- watch (3): @BondekoFun（极早期社交交易产品官号，有官网与视频预热，但暂无代币/mint 可参与，列观察。）, @TapprCash（极早期杠杆交易 App，官网与更新活跃，但无代币/mint 预告，暂列观察。）, @unseendotmoney（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 2026-11-26建立的极早期隐私交易盘官号，私有预测/永续已上线可参与。）
- reject (30): @nick_pennie（Helius 联合创始人个人号，Solana 基础设施成熟项目，非早期打新。）, @0xSehaj（Veranta 代币已在 Base 上线并运营，属已发币老项目。）, @bnbfanX（CEX NEWS 行情/安全新闻 KOL 号，非项目官方号。）, @kellyjgreer（CrucibleCap 投资人个人号，算力/投资话题，非打新项目。）, @taylormalfitano（Broadwaters 研究创始人个人号，AI 电力投资观点，非加密打新。）, @daraladje（Delphi 创始人个人号，Delphi 网络已正式上线运营，成熟项目。）, @sanchitmonga22（RunAnywhere CEO 个人号，AI 基础设施话题，非打新。）, @RyleyOh（Art Blocks 智能合约工程师/生成艺术家个人号，非打新项目。）, @Dogepay_DRC20（2023年老DRC-20项目且$DPAY已发币上线，非极早期新收录。）, @FireblocksHQ（2019年起的老牌加密托管基础设施，非极早期打新。）, @BitcoinPuppets（2022年成立的BTC Ordinals成熟NFT项目，非极早期新收录。）, @TheMazeOS（DogeOS上的小游戏，按规则游戏类不收录。）, @caleb_banister（LayerZero联合创始人个人号，个人号不收录。）, @arilitan（LayerZero前COO个人号，个人号不收录。）, @amiasmg（QED Investors合伙投资人个人号，个人号不收录。）, @QEDInvestors（QED Investors为金融科技风投机构，非极早期打新项目。）, @Bakxys（个人号（LayerZero CBO），ATLAS 已正式上线，非极早期可参与项目官号。）, @EtchytheAlpaca（Etchy 发射台吉祥物 Meme Rune，10 月已发行上线，纯喊单持币待涨，非早期可参与。）, @LayerZero_Labs（LayerZero 官方号但为成熟基础设施，ZRO 已发行多年，非极早期。）, @blakecduncan（Alchemy 工程师个人号，属基础设施讨论，非项目官号且无打新。）, @LoopScale（成熟 Solana 链上信用借贷协议，已有代币与产品多链运营，非极早期。）, @HalseyHuth（PayBox 建设者个人号，非项目官号，产品已上线成熟。）, @PayBox（成熟 AI 代理钱包产品，iOS/Android/桌面多端已上线，非极早期打新。）, @newonpolsia（Polsia 平台自动播报新应用流，非加密打新项目官号。）, @flarememecoins（Flare 生态 Meme 币核查工具，属数据分析媒体，非发射台或打新项目。）, @Frogtoshi_（成熟比特币 NFT 项目 Bitcoin Frogs 创作者个人号，2023 老项目非早期。）, @ryanzarick（LayerZero 联创个人号，Zero/ATLAS 已上线非早期打新标的。）, @wheretogow（交易 KOL 个人号，只评论 Elysium 各类 meme，非项目官号也无官宣打新。）, @OrdDropz（运行中的 Ordinals 发射台，已上线非极早期，无新官宣打新窗口。）, @Etchy（香港娱乐/视频创业个人号，与加密项目 EtchytheAlpaca 无关，非打新官号。）
- 404/失效 (1): @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R2809)：ufNext=1233, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['Elysium']
