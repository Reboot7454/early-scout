# RESULT R3064

- 时间：2026-12-16 23:29 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 152（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 148.224 -> 148.051 | spendUsdEst≈0.1500
- smartFollow: {"calls": 18, "newHits": 3, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1515 -> 1565 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=91 nonNft=75 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=57)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=415, bytes=2881272)

## 新收录 (1 张)

- pumpkingscom｜PumpKings｜@PumpKingsCom｜台子/Meme｜focus:false｜links.x=https://x.com/PumpKingsCom｜官号自称首个玩家共有的链上赌场，明示 fair launch「Coming soon」且仍可参与，属极早期自有官网项目。

## 观察 / 拒绝

- watch (4): @ouragency（极早期账号（6 关注/6 推）自称 coming soon，但无官网、无媒体、无任何加密或参与线索，先观察不建卡。）, @squadsfun（有独立官网 squads.fun 与 Solana 定位的极早期官号，但 0 推文、无任何预告与参与入口，列观察。）, @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: DogeOS 测试网上可编程代币发射台，社区刚开放、明确由 @DogeOS 支持，属极早期且仍可参与。）, @fox_goblin（项目确有第二期 mint 在售且仍可参与，但项目自 2025-02 运行至今近两年、非极早期，近期推文无官号确认的 mint 时间或新阶段预告，故列观察不建卡。）
- reject (29): @mecalor0x（土耳其语 KOL 个人号，内容是对他人 mint 的点评与自述铸造，不是项目官方账号，不收。）, @lukeigel（Kino（AI 视频/音乐工具）创始人个人号，展示模型能力，无任何加密打新要素。）, @yfazar22（印尼个人内容创作者号，谈短视频播放与零星撸毛收益，无项目亦非官号。）, @smolemaru（Web3 艺术家个人号，仅口头称想在 Ink 上做新东西，无官号预告、无 mint 或入口。）, @aakj_g（NFT 收藏者/KOL 个人号，罗列他人 mint 清单与抽奖，非项目官方账号。）, @TheEzperiment（拉各斯线下音乐派对官号，属线下活动，非加密项目，不收。）, @SpoiledBySpoily（加密交易员个人号，内容为行情吐槽与观点输出，非项目官方账号。）, @CarinaLHong（Axiom Math AI 研究成员个人号，AI 数学研究公司，无加密代币或 mint 要素。）, @SpiderPool_com（2014 年运营至今的成熟矿池，已贡献全网约 8% 算力并推进 NYSE 合并，属老项目基础设施，非极早期可参与打新。）, @MynerBtcMining（代币名为 MBTC 的代币已在 Solana/Raydium 上线并可交易，属已发币上线项目，且为重复刷屏的挖矿收益承诺型推广。）, @crypto_ninjas（加密新闻与链上分析媒体号，只做播报解读，无自身发行或参与机会，按规则媒体/KOL 号不收。）, @MetaDAOProject（成熟 Solana 融资平台，本次是平台内第三方项目 Folio 募资（12/14 开始，12/18 结束），非官方自身极早期发行。）, @UnityLabs_Tech（老牌区块链开发/SaaS 公司号，推文为 2027 年 RWA 路线图与沙龙管理软件宣传，无当前可参与的极早期发行。）, @OctoPeepsNFTs（2022 年起的老 NFT 与 Web3 工具团队，最新内容是 Bocto/Octopin 订阅额度调整与二级成交，无新发行可参与。）, @NftNoss（账号自 9 月起停更且仅剩社群口号式短句，无任何新 mint/预售或产品进展，无从参与。）, @ZombabieZ_nft（2022 年 Solana NFT 项目且 bio 显示 MINT LIVE，当前推文均为周边商店与常驻小游戏，属已上线老项目。）, @Companeons（Phase2 预售已开数月、非极早期，属老 NFT 项目，不符合新收录两条门槛）, @repponet（代币已上线并有回购、产品已 live，成熟项目非极早期）, @solskypilots（MINT LIVE 且 2024 年项目、MystiKeys 已运行，非极早期）, @OnchainBridges（2022 年老牌跨链基础设施，无新 mint/预售，非打新）, @UniFy_io（成熟电商 SaaS 平台，无新发行计划，非极早期）, @perptools（PERP DEX 已上线并进入 Season 2，成熟产品非打新）, @GoatzNFT_（2022 年老 NFT 项目、四周年，非极早期）, @LayerZero_Labs（LayerZero 官方公司号，仅 2 条推文、无新发行，老项目不收录）, @ShiniRealms（2023 年老 NFT 项目，时间线以抽奖合作为主，非极早期）, @caleb_banister（个人号（LayerZero 联创），非项目官号，不收录）, @TheChillBugs（已有铸完的 NFT 藏品并已发放持有者版税分红与快照，非极早期；近期推文仅为 Dust Bunnies 联动 GTD 抽奖（他项目 mint），非自家开盘。）, @arilitan（个人号（前 LayerZero 高管，现自述保姆/遛狗），非项目官方推特，无任何打新或开盘信息。）, @amiasmg（QED Investors 合伙人的个人 VC 号，转推为主，内容为金融科技/AI 观点，非项目官号且无任何打新线索。）
- 404/失效 (1): @javapowercoffee
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3065)：ufNext=1565, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['打新']
