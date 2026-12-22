# RESULT R3327

- 时间：2026-12-22 11:01 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 49（SmartFollow 17、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 0、五核心栏 KW 0、Mentions 0 + 候选复核 24）
- GetXAPI: balance_total 119.425 -> 119.373 | spendUsdEst≈0.0470
- smartFollow: {"calls": 17, "newHits": 7, "errors": 1}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2197 -> 2247 (kept=50)
- laneReads: {"LayerZero": false, "Tape/电路": false, "GIWA": false, "DogeEVM": false, "BTC": false, "Starknet": false, "kwCore_打新": false, "kwCore_挖矿": false, "kwCore_台子/Meme": false, "kwCore_CAS20": false, "kwCore_GO盘": false, "kwCore_Elysium": false}
- keywordPromoted=0 nonNft=0 | keywordSentToDs=2 | nonKwSentToDs=10 (probed=12)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=12 | dsFallback=false
- docsSynced: true (candidates=356, bytes=2881829)

## 新收录 (4 张)

- edgenetdotfun｜Edge｜@edgenetdotfun｜台子/Meme｜focus:false｜links.x=https://x.com/edgenetdotfun｜Solana 后量子铭刻发币平台，官号 4 天新且平台已恢复发币，仍可参与。
- autonaiagent｜Auton｜@Autonaiagent｜台子/Meme｜focus:false｜links.x=https://x.com/Autonaiagent｜Solana 上 AI 自主运营的发币平台，官号新、多段演示视频、仍可接入参与。
- crimepadwtf｜crimepad｜@crimepadwtf｜台子/Meme｜focus:false｜links.x=https://x.com/crimepadwtf｜官号自宣 Base 上 pad 且 waitlist 已开放、发布预告视频，符合极早期可参与两条门槛。
- ainktelligence｜Artificial Inktelligence｜@aInktelligence｜打新｜focus:false｜links.x=https://x.com/aInktelligence｜官号 1 天新且刚上线 $INKTELLIGENCE 与 mint 页，仍可参与，极早期 AI agent 项目。

## 观察 / 拒绝

- watch (2): @ligmadotsh（Solana 上私有 AI 产品，官号仅 3 推且无代币/mint 信号，先观察。）, @xlayer（官号零推文、关注仅 58、2014 年老号，疑似占位号，仅第三方 WatchLink 提及）
- reject (12): @bencirc（Circular.fi 创始人个人号，且为已运营多年的 Solana 基础设施/分析公司。）, @spawn（AI 生成多人游戏的游戏平台，属游戏类且无加密发行信号。）, @esmeralda_inst（加州 Cloverdale 家庭社区地产项目，与加密打新无关。）, @appllamaio（AI 应用设计/口味层工具（MCP、Skill），无代币或发行信号，属工具非打新。）, @poweruserlg（AI 安全/e-acc 研究者个人号，非项目官号，无发行信息。）, @bencirc（个人号（Circular.fi CEO），非项目官号）, @ligmadotsh（AI 聊天/写作产品，无代币发行或 mint 预告，非打新标的）, @spawn（AI 多人游戏产品（游戏类不收），且为成熟账号非极早期）, @esmeralda_inst（美国住房/社区规划项目，与加密打新无关）, @appllamaio（AI 应用设计工具（MCP/Skill），无代币或 mint 预告，非打新标的）, @poweruserlg（个人号（AI 安全/研究讨论），非项目官号）, @zh（个人开发者号（Rust CLI 钱包等开源项目），非项目官号）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3328)：ufNext=2247, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['GO盘']
