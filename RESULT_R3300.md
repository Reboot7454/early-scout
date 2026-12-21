# RESULT R3300

- 时间：2026-12-21 21:29 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 47（SmartFollow 17、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 0、五核心栏 KW 1、Mentions 0 + 候选复核 20）
- GetXAPI: balance_total 121.222 -> 121.168 | spendUsdEst≈0.0450
- smartFollow: {"calls": 17, "newHits": 0, "errors": 1}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 847 -> 897 (kept=50)
- laneReads: {"LayerZero": false, "Tape/电路": false, "GIWA": false, "DogeEVM": false, "BTC": false, "Starknet": false, "kwCore_打新": false, "kwCore_挖矿": false, "kwCore_台子/Meme": false, "kwCore_CAS20": true, "kwCore_GO盘": false, "kwCore_Elysium": false}
- keywordPromoted=0 nonNft=0 | keywordSentToDs=0 | nonKwSentToDs=10 (probed=14)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 | dsFallback=false
- docsSynced: true (candidates=368, bytes=2894196)

## 新收录 (0 张)

- 无新增收录

## 观察 / 拒绝

- watch (1): @monketrade_（官号 0 推文、无任何自己发布的预告，仅被聪明号追踪捕获，产品像预测市场与行情终端，等官号发声再判断。）
- reject (9): @PONSCATS（已上线休闲游戏加2%每日USDT质押，属于游戏与高息资金盘性质，Mines只是新玩法，不是代币首发。）, @jujuofthe234（个人生活号，内容是日常与 303garage，没有项目官号定位或代币预告。）, @bloklakecom（做链上数据 API「按量付费数据」的基础设施工具，不是代币首发或极早期打新。）, @0xNurstar（个人创始人KOL号，内容为AI安全与开源agent工具，不是项目官号也不涉及打新。）, @tpae（个人创始人号，推广本地 AI 开源项目 Osaurus，属 AI 基础设施，非打新。）, @OpenSats（老牌比特币开源资助非营利组织，只有资助与访谈发布，不是打新项目。）, @BarryOpenSource（个人比特币观点号，内容是对 MSTR 和 ETF 的批评，不是项目官号。）, @IamVeeraa_（个人 AI 工具 KOL号，推文是教程与带联盟链接，不是项目官号。）, @Icey152062（个人赏金与活动聚合号，转发各类竞赛和招聘，不是项目官方推特。）
- 404/失效 (1): @Bless
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3301)：ufNext=897, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['挖矿']
