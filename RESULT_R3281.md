# RESULT R3281

- 时间：2026-12-21 11:59 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 51（SmartFollow 17、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 1、五核心栏 KW 0、Mentions 0 + 候选复核 24）
- GetXAPI: balance_total 122.732 -> 122.676 | spendUsdEst≈0.0490
- smartFollow: {"calls": 17, "newHits": 1, "errors": 1}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 3014 -> 3064 (kept=50)
- laneReads: {"LayerZero": false, "Tape/电路": false, "GIWA": false, "DogeEVM": true, "BTC": false, "Starknet": false, "kwCore_打新": false, "kwCore_挖矿": false, "kwCore_台子/Meme": false, "kwCore_CAS20": false, "kwCore_GO盘": false, "kwCore_Elysium": false}
- keywordPromoted=5 nonNft=5 | keywordSentToDs=2 | nonKwSentToDs=10 (probed=19)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=2 | dsFallback=false
- docsSynced: true (candidates=378, bytes=2904877)

## 新收录 (1 张)

- longaixyz｜LONG AI｜@Longaixyz｜台子/Meme｜focus:false｜links.x=https://x.com/Longaixyz｜12-16 新建的极早期官号，仅 2 条原创推文（视频+图片预热）并公布 $LA 合约，符合极早期官号预告收录标准。

## 观察 / 拒绝

- watch (1): @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: DogeOS 官方背书的模块化发射台官方账号；账号极早期（tw=59/fol=52），产品已开放注册，仍可参与。）
- reject (10): @migo5468（个人 NFT/Web3 玩家号，仅转发吹捧 @Pixelateids，非项目官方账号。）, @CypherPunksArt（已持续 143 天每日拍卖的 NFT 老项目，非极早期且已上线运作。）, @Kiplingg_ETH（个人号（1 粉 2 推），仅发帖提醒 GIWA 钓鱼 RPC 风险，非项目官号也无打新动作。）, @austinellismohr（生物混合计算科研人员个人号，与加密打新无关。）, @GuillaumeAIinSF（AI 数学证明基础设施创业者个人号（Left to Solve），非加密打新项目。）, @airseller0（个人 KOL/喊单号（挂 TG 群），内容为梗图和转发，非项目官方账号。）, @michelMX65（个人 Degen 交易员/喊单号，复盘 Marvin、Flap 等已涨代币，非项目官号。）, @spizia_mdd（个人 degen 号，以转推为主讨论 $STOCKCOIN 等，非项目官方账号。）, @PainBnb（6.4 万推文的 BNB 生态科普/内容号，非极早期项目官号，无发行或铸造动作。）, @VibeCoinOnAnon（这是已发行的老 Meme 币（账号 2025-10 创建，有上千持币者，且每日发布 gm 式闲聊推文），没有极早期可参与机会，不符合收录门槛。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3282)：ufNext=3064, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['台子/Meme']
