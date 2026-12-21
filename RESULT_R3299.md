# RESULT R3299

- 时间：2026-12-21 20:59 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 42（SmartFollow 17、UF 批量 4 次覆盖 50 号、Must 2、ThinWatch 批量 19、六薄栏独立 KW 0、五核心栏 KW 0、Mentions 0 + 候选复核 20）
- GetXAPI: balance_total 121.276 -> 121.232 | spendUsdEst≈0.0400
- smartFollow: {"calls": 17, "newHits": 2, "errors": 1}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 797 -> 847 (kept=50)
- laneReads: {"LayerZero": false, "Tape/电路": false, "GIWA": false, "DogeEVM": false, "BTC": false, "Starknet": false, "kwCore_打新": false, "kwCore_挖矿": false, "kwCore_台子/Meme": false, "kwCore_CAS20": false, "kwCore_GO盘": false, "kwCore_Elysium": false}
- keywordPromoted=0 nonNft=0 | keywordSentToDs=0 | nonKwSentToDs=10 (probed=14)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 | dsFallback=false
- docsSynced: true (candidates=368, bytes=2894036)

## 新收录 (1 张)

- therminkdotxyz｜Thermink｜@Therminkdotxyz｜台子/Meme｜focus:false｜links.x=https://x.com/Therminkdotxyz｜官号自建 Ink 链发射台（防狙击税机制）极早期，0.005 ETH 即可开盘参与，$THERMINK 当日上线。

## 观察 / 拒绝

- watch (1): @monketrade_（官号 0 条推文、仅产品站，极早期但无任何发射/参与信息，列观察。）
- reject (8): @0xfrench69（个人 alpha 搜寻号，无官推原创、无项目/代币，非打新项目。）, @0xNurstar（AI Agent 开发者个人号（Aeon/Diel Cloud），属基础设施+个人 KOL，不属打新。）, @PONSCATS（Solana 猫咪游戏，主推 USDT/SOL 存款每日 2% 收益模式，游戏+资金盘性质，非打新且高风险。）, @jujuofthe234（个人号，仅闲聊与 @303garage 互动，无项目方发射信息。）, @bloklakecom（链上数据按量付费分析平台（基础设施/数据服务），无代币发射与参与入口。）, @tpae（创始人个人号（Osaurus AI 本地 AI），属 AI 基础设施且为个人号，不属打新。）, @IamVeeraa_（AI/Web3 KOL 个人号，接合作推广，无项目方发射信息。）, @Icey152062（竞赛/空投信息聚合 KOL，导流 Telegram 频道，非项目官方号。）
- 404/失效 (1): @Bless
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3300)：ufNext=847, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['打新']
