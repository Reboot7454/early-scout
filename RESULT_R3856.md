# RESULT R3856

- 时间：2027-01-02 16:31 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 142（SmartFollow 17、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 102.482 -> 101.915 | spendUsdEst≈0.1380
- smartFollow: {"calls": 17, "newHits": 0, "errors": 1}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 594 -> 644 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=45 nonNft=41 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=46)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=372, bytes=2988150)

## 新收录 (1 张)

- trypumpwalk｜PUMP WALK｜@tryPumpWalk｜台子/Meme｜focus:false｜links.x=https://x.com/tryPumpWalk｜极早期官号（tw=8/fwing=5）有独立官网与图片预告，GPS 寻宝 meme 玩法仍可参与

## 观察 / 拒绝

- watch (2): @1417_Paradigma（个人号（非项目官号），但 01-02 称与 @AmmoraHQ 在 GIWA Sepolia 上线测试网发射台 Liberty，需找到项目官号核实后再判断是否建卡。）, @OrdDropz（Ordinals 发射与交易平台本身已经运营；官号近期只转推他人的活动，没有自身新发行预告，因此列入观察。）
- reject (31): @louisregis（个人创始人号，ProprXYZ 已运营且非极早期打新项目）, @PlayStonkville（P2E 游戏且 $VILLE 已发币上线，属游戏类不收）, @PumpniteSol（游戏类项目（Grok 生成岛屿射击游戏），按规则游戏不收）, @TheWirehouse（$QWIRE 已上线交易，属已发币老项目）, @BoomtownBarons（仅转推无原创，且为 Wirehouse 附属游戏项目）, @playstayup（$STAYUP 代币已上线（CA 已公布并 LIVE），属已发币项目）, @tinyworldsapp（$TINY 代币已发币上线，且为工具/游戏类）, @LM_S1R（SIR 生态 meme 已发币且已有 18 万持有人，非极早期）, @DiabloGrok5sol（游戏类项目（Grok 5 重建 Diablo），按规则游戏不收）, @RogatoGame（ROGATO 是游戏项目（闲置 RPG，游戏占 80%、首测 01-10），按规则游戏类不收，未代币化也未开盘。）, @LayerZero_Labs（LayerZero Labs 官方号，项目已成熟、ZRO 早已上线并公告自购 1000 万美元，非极早期。）, @sonsofsatoshi0（Sons of Satoshi 是比特币 Ordinals 系列，已在 Magic Eden 上线并有衍生系列，属已发币/老项目。）, @D3lMundos（Del Mundos 已发行 10,000 件手工 NFT、RWA 系列并多次合作拍卖，属已上线老项目。）, @DogiDrc20（DOGI 自 2023 年 3 月作为首个 DRC20 公平铸造发行，已有万余持有者，属已上线老项目。）, @interlinkAg（该号是 InterLink 中文大使个人号（非项目官号），且项目挖矿已运行多年、V6.0.5 已发布，不属极早期新打新。）, @TheSuitedApes（Suited Ape Society 为 2024 年起的成熟 NFT/钱包生态（Fight Night #14、Suited Wallet），非极早期项目。）, @kumamiworld（Kumami World 为 2025 年起的 Web3/AI 学习应用，当前推文为资讯转载与合作公告，非极早期打新。）, @caleb_banister（LayerZero Labs 联合创始人个人号，非项目官方推特，推文为日常内容。）, @LoukaTxs（Kaspa 链上转账可视化与行情播报工具，非打新项目，也无 mint/预售或参与入口。）, @arilitan（个人号（前 LayerZero CPO），简介自述保姆/遛狗，无任何项目或打新信息。）, @amiasmg（QED Investors 合伙人的个人号，讨论金融科技与 AI，非打新项目。）, @QEDInvestors（老牌风投机构账号，只有行业报告与监管解读，非项目官号。）, @Bakxys（LayerZero Labs CBO 个人号，谈 ATLAS 等已成产品，非极早期新发行。）, @blakecduncan（Alchemy 工程师个人号，只聊以太坊升级与 AI 智能账户，属基础设施讨论。）, @LoopScale（成熟 DeFi 借贷协议（3.6 万粉，2021 年建号），发的是收益率与存款入口，非极早期。）, @HalseyHuth（PayBox/Moonpay 成员个人号，谈 agentic 支付与行业观察，非新项目发行。）, @PayBox（已上线并规模化（57 万+ 用户、获奖）的 AI Agent 钱包产品，非极早期新项目。）, @omniriskio（风险管理/行情情报号，只发交易心态与链上风险科普文案，无任何发行或参与入口。）, @ryanzarick（这是 LayerZero 联合创始人兼 CTO 的个人账号，并非新项目账号，没有可参与的早期 mint 或预售。）, @minocraft_app（项目是已上线的 P2E 挖矿游戏，且没有自身代币 mint 或预售，游戏类不收录。）, @TRONSCAN_ORG（TRON 官方区块浏览器属于基础设施老项目，并非打新标的。）
- 404/失效 (1): @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3857)：ufNext=644, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['台子/Meme']
