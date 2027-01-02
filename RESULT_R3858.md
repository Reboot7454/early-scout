# RESULT R3858

- 时间：2027-01-02 17:31 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 140（SmartFollow 17、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 101.114 -> 100.485 | spendUsdEst≈0.1360
- smartFollow: {"calls": 17, "newHits": 0, "errors": 1}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 694 -> 744 (kept=50)
- laneReads: {"LayerZero": false, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=45 nonNft=42 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=46)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=373, bytes=2990670)

## 新收录 (4 张)

- playstayup｜STAY UP｜@playstayup｜台子/Meme｜focus:false｜links.x=https://x.com/playstayup｜官号已发CA并宣布「VERY soon」上线，游戏+奖池机制明确，仍处极早期可参与。
- tinyworldsapp｜Tiny World Builder｜@tinyworldsapp｜打新｜focus:false｜links.x=https://x.com/tinyworldsapp｜官号已发CA并连续发布世界构建产品预告视频/图片，互动高，属极早期可参与项目。
- runetch-xyz｜Runetch｜@Runetch_xyz｜台子/Meme｜focus:false｜links.x=https://x.com/Runetch_xyz｜官号 12-30 新建仅 17 关注，Launchpad 今日刚上线、任何人可立即发 Bitcoin Rune 市场，极早期且可参与。
- siblebd｜Sible Network｜@SibleBD｜挖矿｜focus:false｜links.x=https://x.com/SibleBD｜Sible Network 官方账号，免费手机挖矿正在进行，$SIB 未上线（计划 2027 上市），仍属极早期且可参与

## 观察 / 拒绝

- watch (3): @luciaprotocol（Season 1 空投仍可参与且 TGE 在 2027 Q1，但账号 2022 年即存在、B2B 营销基础设施定位，极早期程度不足，先放观察。）, @mertfeo（FreerAI 创始人个人号，官方账号为 @Freerai_；其发射台仍在 Solana Devnet 测试、尚未主网上线，因此先列入观察，暂不建卡）, @Finance__Nomad（这是博主（KOL）的白名单抽奖账号，并非项目官方账号；其提及的 @Dotgent_、@g00z_NFT、@PixelFeathersRH 仅属第三方线索，待各官方账号自行发言后再判断）
- reject (27): @BoomtownBarons（官号仅5条转推、无任何原创内容与预告，无法确认项目自身在推进。）, @kingelliot22（个人KOL/CM账号，非项目官号，内容为转推与推广。）, @COTgame_（游戏项目，按规则游戏类不收。）, @CeasefireDotFun（游戏类项目且已发币上线，按规则不收。）, @WhaleFinance（新闻/行情资讯类账号，非打新项目。）, @GangMapSite（社区地图研究类内容，非加密打新项目。）, @KotNGame（像素平台游戏，按规则游戏类不收。）, @LM_S1R（已发币且宣称18万持币的meme，非极早期可参与项目。）, @LayerZero_Labs（LayerZero 官方号且 ZRO 早已上线，属成熟基础设施，非打新标的。）, @sonsofsatoshi0（2024 年成立的 Ordinals NFT 系列，Magic Eden 上早已开售，属老项目。）, @D3lMundos（Del Mundos NFT 于 2026 年 1 月已发行 10,000 件并多次 RWA 拍卖，属成熟老项目。）, @DogiDrc20（DOGI 是 2023 年 3 月首个 DRC20，已上线且 11,000+ 持有者，老项目不再收录。）, @TheSuitedApes（2024 年即成立的 NFT/RWA 项目，Suited Wallet 已上线运营，属老项目。）, @caleb_banister（LayerZero Labs 联合创始人个人号，日常推文，非项目方打新号。）, @1417_Paradigma（个人观察/KOL 号，仅提及 GIWA Sepolia 测试网发射台 Liberty，非官号且无打新窗口。）, @Tokenized99（Pi 社区个人 KOL 号，推广手机挖矿 App 与邀请码，个人号+挖矿返佣，不收。）, @arilitan（Ari Litan 的个人号，属于前 LayerZero 高管；该账号是个人号而非项目官号，没有面向公众的参与入口）, @amiasmg（QED 投资人的个人号，内容为 fintech 观点，非项目官号）, @QEDInvestors（风险投资机构官号，发 fintech 行业报告，没有代币发行或 mint）, @Bakxys（LayerZero CBO 的个人号，内容为个人发言，非项目官号）, @blakecduncan（Alchemy 工程师个人号，讨论以太坊与 agent 技术，非项目官号）, @LoopScale（已上线的 Solana 借贷协议老项目，有 3.6 万关注，仅做产品运营，非新发行）, @HalseyHuth（PayBox 团队成员的个人号，内容为个人观点，非项目官号）, @PayBox（PayBox 已正式上线并获行业奖项，拥有 4.5 万关注，属于成熟基础设施产品，无新代币/mint）, @omniriskio（AI 风险数据、情报类产品账号，只做内容输出，无代币、mint 或早期参与机制）, @MeteoraEco（@MeteoraEco 是 Meteora 生态官方账号，粉丝 1.8 万、推文 3 万余条，属于成熟项目官方账号，并非极早期、仍可参与的项目）, @ryanzarick（这是 LayerZero 的 CTO 个人账号；所谈 Zero 与 ATLAS 都是已上线的基础设施，并非仍可参与的极早期打新项目）
- 404/失效 (2): @Lift, @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3859)：ufNext=744, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['Elysium']
