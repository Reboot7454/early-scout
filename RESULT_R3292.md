# RESULT R3292

- 时间：2026-12-21 17:29 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 46（SmartFollow 17、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 1、五核心栏 KW 1、Mentions 0 + 候选复核 20）
- GetXAPI: balance_total 121.713 -> 121.662 | spendUsdEst≈0.0440
- smartFollow: {"calls": 17, "newHits": 0, "errors": 1}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 447 -> 497 (kept=50)
- laneReads: {"LayerZero": false, "Tape/电路": false, "GIWA": false, "DogeEVM": false, "BTC": false, "Starknet": true, "kwCore_打新": false, "kwCore_挖矿": false, "kwCore_台子/Meme": false, "kwCore_CAS20": true, "kwCore_GO盘": false, "kwCore_Elysium": false}
- keywordPromoted=0 nonNft=0 | keywordSentToDs=0 | nonKwSentToDs=10 (probed=11)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 | dsFallback=false
- docsSynced: true (candidates=369, bytes=2894804)

## 新收录 (0 张)

- 无新增收录

## 观察 / 拒绝

- watch (0): 无
- reject (10): @Therminkdotxyz（$THERMINK 已发币上线且 LP 已锁定，代币进入交易与回购销毁阶段，非未开盘打新）, @santamousesol（$SANTAMOUSE 已带合约上线交易，时间线仅表情包视频/图片预热，无 mint 或预售可参与环节）, @SeizeEndowments（Stanford 教授个人号，内容为教学与技术杂谈，非项目官方打新账号）, @afterpartyworld（已上线运营的链游，$PARTY 代币在用，属游戏类排除项）, @rootbitlang（Solana 编程语言开源基础设施项目，官号明确声明无官方代币）, @hydra_ai_base（$HYDRA 已在 Base 上线并销毁 2% 供应，属已发币的 AI 代理项目）, @Robodata_（Solana 机器人训练数据市场，合约已公开并运营任务，属已发币的基础设施/市集）, @tectonicxyz（成立一年多的后量子加密企业号，内容为行业科普与新闻，无代币或发行计划）, @ProprXYZ（已规模化运营的 perp 自营交易平台，月营收与赔付公开，属成熟台子）, @sbs0x（2021 年注册的个人 KOL 号，仅发表 $wld/$ant 行情观点，非项目官方）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3293)：ufNext=497, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['GO盘']
