# RESULT R3654

- 时间：2026-12-29 09:46 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 150（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 110.552 -> 110.549 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2962 -> 3012 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=65 nonNft=62 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=50)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=448, bytes=3053804)

## 新收录 (0 张)

- 无新增收录

## 观察 / 拒绝

- watch (3): @renaissCLTB（Renaiss 生态收藏品协议子号，仅活动打卡与 Stoxes 合作预告，无具体 mint 窗口）, @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: DogeOS 上极早期发射台，官号明确 testnet 已开放、可创建代币，仍可参与）, @Anubis_Labs（这是 AnubisChain 的生态孵化与资本引擎官号，本身没有发行或 mint；但该生态仍处于极早期，因此列为观察候选，用于持续发现其生态内的早期项目。）
- reject (31): @InkHubHQ_（Ink 链资讯/榜单聚合号，非项目官号，无打新参与入口）, @SubwayRunCoin（代币已上线并公布 CA，属已发币 meme，非极早期可参与）, @CrabStar_io（Solana 游戏/社区项目，游戏类按规则不收）, @runmoney_app（Base 上跑步存币理财应用，基础设施/产品类，非打新）, @CyberBu11（个人 NFT 收藏/KOL 号，非项目官号）, @QuestAndTrade（浏览器 RPG 游戏且代币 $EGGS 已上线交易，游戏类不收）, @HeyResearch（多链 Builder 情报/研究平台，基础设施类，非打新）, @playlumenfield（浏览器像素农场游戏，游戏类按规则不收）, @SaiyanCryptoZ（个人加密 KOL 号，非项目官号）, @MrDegenWolf（老项目/个人号，已发币且非极早期，无新发射预告）, @Oringold_（CAS20 新闻科普解读类 KOL 号，非发射台或代币首发）, @amiasmg（QED 合伙人个人号，非项目官号，无发射预告）, @HumanBehindArt（无任何推文、无预告、无参与入口，无法确认极早期可参与）, @grapegodcoin（已发币上线（fair launch 已开），非极早期未开盘项目）, @QEDInvestors（传统 VC 机构号，非加密打新项目）, @inkbitsv4（tw=0 无任何预告内容，无法确认极早期可参与）, @RaccooonForge（TapeCircle 工具/基础设施类账号，非打新发射项目）, @Bakxys（LayerZero CBO 个人号，非项目官号，无新发射预告）, @LayerZero_Labs（LayerZero 的官方公司号，项目早已发币上线，并非处于可参与的极早期阶段；这条推文只是公司增持 ZRO 的公告。）, @blakecduncan（这是 Alchemy 工程师的个人号，内容为技术科普，不是项目官号，也不是发行主体。）, @LoopScale（Loopscale 是已上线的借贷协议，各条金库和产品都在正常运营，属于成熟老项目，不是早期打新机会。）, @HalseyHuth（Moonpay 与 Paybox 成员的个人号，内容为行业评论与转发，不是项目官号。）, @PayBox（PayBox 是已上线的 AI 代理钱包产品，iOS、Android 和 Web 全端可用；它有 4.5 万关注者，属于基础设施类成熟产品，不是极早期项目，也没有正在进行的 mint 或预售。）, @kleffew94（x402 作者之一，属于 Coinbase、Replit 背景的个人号，发布的是观点和测评，不符合收录条件。）, @terencechain（Offchain Labs 与以太坊核心开发者的个人号，只讨论以太坊抗量子升级，属于基础设施研究内容，不是打新。）, @HODLonAnubis（$HODL 已经发币上线，市值一度达到 2000 万美元，属于已发行 meme，不是仍可参与的极早期项目。）, @AstraCoreGlobal（这是已上线的钱包与 DEX 基础设施账号，它推广的 $CALLDOG 与 $CA 已于 12-28 上线 Anubis Chain，不是它自身发行的极早期项目。）, @caleb_banister（LayerZero 联合创始人个人号，只有闲聊与转推，没有新项目或开盘信号，按规则个人号不收。）, @Rocket_Swap_（已上线的 DEX 产品号（2023 年建号），推文只做社区问答与功能宣传，没有新代币发行或极早期参与入口。）, @curb_marketx（$BOXCAT 已在 X Layer 上通过 @Ignixbot 发行并开始交易（CA 已公开），且产品已 Live，属于已发币上线，无可参与的极早期空档。）, @arilitan（LayerZero 前 COO 的个人生活账号，自述保姆与遛狗，仅 2 条原创且无项目动态，个人号不收。）
- 404/失效 (1): @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3655)：ufNext=3012, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['打新']
