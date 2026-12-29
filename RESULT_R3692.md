# RESULT R3692

- 时间：2026-12-30 06:16 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 141（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 109.534 -> 109.527 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1745 -> 1795 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=50 nonNft=47 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=41)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=447, bytes=3059045)

## 新收录 (1 张)

- xplorelaunch｜xplore.build｜@xplorelaunch｜台子/Meme｜focus:false｜links.x=https://x.com/xplorelaunch｜X Layer 上 Agent 优先发射台今日刚上线，官号仅 4 条推文、仍可直接用 Agent 发币并分 70% OKB 手续费，属极早期可参与的台子。

## 观察 / 拒绝

- watch (2): @luciaprotocol（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 项目官号；Pre-TGE 状态，Season 1 空投进行中，封闭公测开放，仍可参与。）, @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: DogeOS 官方发射台极早期官号，测试网已全开，可创建并交易代币，仍可参与。）
- reject (31): @AmbitiousTuu（个人玩家号，只是转发并晒自己申请 Ginko Seed、去排队其他项目，并不是项目自己的官号，所以不符合「项目自己的官方推特」这一条。）, @Ox_pms（名字虽然带 protocol，但内容全是 NFT 项目的抽奖活动（做 giveaway、发白名单），其实是 KOL 和抽奖号，并不是项目自己的官方推特。）, @bsentrylauncher（项目自己的官方推特确实极早期、粉丝也少，但官方已在 12-30 02:19 宣布正式上线于 Ink 并公布 CA，空投也已完成，属于「已发币上线」的情况，故不收录。）, @Nishat20907456（这是一个个人 KOL 抽奖号，内容是替 @Cosmizzu、@hoodapesociety、@TheShonenSaga 转发 GTD 抽奖活动，不是项目自己的官方推特。）, @JosephineOriak_（她是个人 memecoin 交易者和内容作者，只是讨论别人项目的 mint（如 @rybinfx、@BlowFlyHQ 等），不是任何项目自己的官方推特。）, @cRs727（这是 NFT 艺术家个人号，正在推自己的 #1337Skulls 系列（用 leet 拼写发推），不是打新项目官号，况且已经上线在各自行发售。）, @CrackedDev（它算是 Ink 上 @inkulecat 的官方推特，但推文里已经带着 CA 大张旗鼓地推广交易，说明代币已经发币上线，不属于「极早期仍可参与」。）, @AjayKP0786（这是喊单型个人号，粉丝只有 10 个，几乎全是转推，仅有一条在喊 @Opanarchyai $OPAN，不是项目自己的官方推特。）, @RodinsRevenge（这是个人政治和历史话题号，全是碎碎念，跟加密项目的官方推特无关。）, @jessexai_（这是 AI 和机器人领域的媒体 KOL 号，发的是行业动态和观点，不是加密项目的官方推特。）, @Treggs6（个人 KOL/顾问号：只评述 Launch to Seed 代币机制，并非项目官号，也无 mint 或参与入口。）, @amiasmg（QED 合伙人个人号，内容为 fintech 和 VC 观点，无项目官号或打新动作。）, @OnChainGm（测试网水龙头和跨链桥聚合工具，已运行逾一年，属于已上线基础设施，并非打新项目。）, @MiningWithVijay（挖矿和空投推广返佣 KOL，内容全为带邀请码的推广，不是项目官号。）, @SlateAgent（$SLATE 已通过 Montra 在 Elysium 免费发行并上线交易，因此属于已经发币上线。）, @QEDInvestors（全球 fintech VC 机构号，内容为行业报告和投资观点，无项目发行。）, @Bakxys（LayerZero CBO 个人号，ATLAS 已上线运营，无早期参与机会。）, @BoomBotsOnSui（Sui 链游戏项目且 $BOOM 已流通上线，属于游戏和已发币，不在收录范围。）, @LayerZero_Labs（LayerZero 官方母体账号，ZRO 早已上线，属成熟基础设施方而非极早期打新项目。）, @blakecduncan（Alchemy 工程师个人号，讨论智能账户与以太坊升级，非项目官方号也无发行。）, @LoopScale（Solana 上已成熟运行的订单簿借贷协议，金库产品持续在运营，属老项目非早期打新。）, @HalseyHuth（个人号（MoonPay 员工、PayBox 关联者），内容为个人观点与技术评论，非项目官号。）, @PayBox（已有 iOS/Android/桌面端成熟产品的 AI Agent 钱包基础设施，4.5 万粉丝，无新代币发行线索。）, @kleffew94（个人号（x402 合著者、前 Coinbase/Replit），仅技术观点输出，非项目官号。）, @caleb_banister（LayerZero Labs 联合创始人个人号，项目早已上线且无新发行，属个人号。）, @arilitan（前 LayerZero 高管、现投资人个人号，推文为个人感想，非项目官方号。）, @omniriskio（AI 加密风险分析内容号，推文为盘面观点文案，无官方发行、mint 或可参与入口。）, @ZeroScanNet（LayerZero Zero 链的第三方区块浏览器/数据看板，属基建工具号，非打新、无 mint 或预售参与入口。）, @agora_（日本个人号，0 关注，内容为动漫评论与私人情感吐槽，与加密打新完全无关。）, @dogdamassa（$DOG（Bitcoin Rune 840000:3）已上线多年的老 Meme 社区号，非极早期新项目，无 mint 或预售。）, @ianai_lab（$DOG 社区 KOL/内容号，发每日科普与 BTC/DOG 行情分析，属媒体型账号且标的已上线。）
- 404/失效 (1): @marygooneratne
- 软债探测：{"canton": "err", "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3693)：ufNext=1795, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['GO盘']
