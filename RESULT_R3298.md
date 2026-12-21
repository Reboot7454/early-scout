# RESULT R3298

- 时间：2026-12-21 20:29 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 44（SmartFollow 17、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 0、五核心栏 KW 0、Mentions 0 + 候选复核 20）
- GetXAPI: balance_total 121.33 -> 121.283 | spendUsdEst≈0.0420
- smartFollow: {"calls": 17, "newHits": 2, "errors": 1}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 747 -> 797 (kept=50)
- laneReads: {"LayerZero": false, "Tape/电路": false, "GIWA": false, "DogeEVM": false, "BTC": false, "Starknet": false, "kwCore_打新": false, "kwCore_挖矿": false, "kwCore_台子/Meme": false, "kwCore_CAS20": false, "kwCore_GO盘": false, "kwCore_Elysium": false}
- keywordPromoted=0 nonNft=0 | keywordSentToDs=0 | nonKwSentToDs=10 (probed=12)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 | dsFallback=false
- docsSynced: true (candidates=369, bytes=2895489)

## 新收录 (3 张)

- squinkmine｜squinkmine｜@squinkmine｜挖矿｜focus:false｜links.x=https://x.com/squinkmine｜官号定位为 Ink 上的可挖 meme 币，Discord alpha-1 极早期捕获，仍可参与，按新门槛收录。
- aiex-sol｜AIEX｜@aiex_sol｜打新｜focus:false｜links.x=https://x.com/aiex_sol｜Solana AI 能源 Meme 项目，官号确认 12/27 16:00 EST 在 pump.fun 首发，仍可参与。
- pebblecityworld｜Pebble City｜@pebblecityworld｜打新｜focus:false｜links.x=https://x.com/pebblecityworld｜INK 上极早期 Pebble City 项目官号，Discord 聪明号追踪捕获，仍可参与，按新门槛收录。

## 观察 / 拒绝

- watch (0): 无
- reject (7): @OpenSats（2020 年成立的比特币开源资助基金，非早期打新项目，已成熟运作。）, @BarryOpenSource（个人 KOL/开源开发者账号，非项目官方打新号，且无发射信息。）, @PONSCATS（Solana 猫主题游戏项目，已有 farming 与新游戏测试，属游戏类，按规则不建卡。）, @tectonicxyz（后量子加密基础设施公司号，发布行业科普与 newsletter，非打新或发射台。）, @stencil_labs（开发工具/终端产品已上线并被 fal 收购，属基础设施，非打新。）, @bloklakecom（链上数据查询/API 产品，已发布博客与示例，属基础设施，非打新。）, @monketrade_（交易终端/预测市场工具，非代币首发或发射台，属基础设施工具。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3299)：ufNext=797, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['Elysium']
