# RESULT R3248

- 时间：2026-12-20 19:30 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 40（SmartFollow 17、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 0、五核心栏 KW 0、Mentions 0 + 候选复核 20）
- GetXAPI: balance_total 125.455 -> 125.413 | spendUsdEst≈0.0380
- smartFollow: {"calls": 17, "newHits": 0, "errors": 1}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1364 -> 1414 (kept=50)
- laneReads: {"LayerZero": false, "Tape/电路": false, "GIWA": false, "DogeEVM": false, "BTC": false, "Starknet": false, "kwCore_打新": false, "kwCore_挖矿": false, "kwCore_台子/Meme": false, "kwCore_CAS20": false, "kwCore_GO盘": false, "kwCore_Elysium": false}
- keywordPromoted=0 nonNft=0 | keywordSentToDs=0 | nonKwSentToDs=10 (probed=11)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 | dsFallback=false
- docsSynced: true (candidates=407, bytes=2937100)

## 新收录 (0 张)

- 无新增收录

## 观察 / 拒绝

- watch (1): @yvngxruddy2_0（在自建 Tessera（免费社区/铸造分析平台）且域名上线，但暂无代币发行或铸造入口，先列观察。）
- reject (9): @NostraaProo（法文体育竞猜下注号，自述为“提醒用副号”，与加密打新无关。）, @Yizhiyangfund（个人 KOL 喊单号，发 Solana/Base 彩票式代币地址叫单，非项目官方推特。）, @chasers24k（发布本地大模型资讯与跑分评测的 AI 媒体号，与打新无关。）, @Ushah999（个人 NFT 创作者/接广 KOL，转述他人 GRUBZ 铸造信息，非项目官号。）, @_kodziak（个人号运营小游戏/命名工具“touch grass”，属游戏与个人项目，无代币或铸造开盘。）, @Onebozz_（社区管理/视频创作者个人号，讨论自己扫货与求 whitelist，非项目官号。）, @inkatfun（已是带合约地址的已上线 meme（$INKAT/NVDA，hookit.fun），按已发币上线不收。）, @shaanspatels（Slash 高管个人号，只发团队/行程内容，无发行线索。）, @Thaolarry01（大使/ storyteller 长文测评号，点评 Amadeus、Primus 等第三方项目，非官号。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3249)：ufNext=1414, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['Elysium']
