# RESULT R3297

- 时间：2026-12-21 19:59 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 41（SmartFollow 17、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 0、五核心栏 KW 0、Mentions 0 + 候选复核 20）
- GetXAPI: balance_total 121.388 -> 121.34 | spendUsdEst≈0.0390
- smartFollow: {"calls": 17, "newHits": 1, "errors": 1}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 697 -> 747 (kept=50)
- laneReads: {"LayerZero": false, "Tape/电路": false, "GIWA": false, "DogeEVM": false, "BTC": false, "Starknet": false, "kwCore_打新": false, "kwCore_挖矿": false, "kwCore_台子/Meme": false, "kwCore_CAS20": false, "kwCore_GO盘": false, "kwCore_Elysium": false}
- keywordPromoted=0 nonNft=0 | keywordSentToDs=0 | nonKwSentToDs=10 (probed=11)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 | dsFallback=false
- docsSynced: true (candidates=369, bytes=2895998)

## 新收录 (1 张)

- web420protocol｜WEB420｜@WEB420protocol｜打新｜focus:false｜links.x=https://x.com/WEB420protocol｜官号极早期（tw=4，2026-10-30 建号），项目定位为 Robinhood Chain 上的代币驱动生态并发布官方预告视频，仍在早期可参与阶段。

## 观察 / 拒绝

- watch (2): @squinkmine（官号仅 2 关注、0 条推文，只有 bio 自称 Ink 上的可挖 meme 币，无任何官号预告，先列观察；有首发预告后即可收录。）, @pebblecityworld（Ink 上 1515 Pebble 系列的新建官号（217 关注、0 推文），仅有 bio 描述，尚无官号预告，先列观察。）
- reject (7): @PONSCATS（Solana 游戏项目且宣称 USDT 日化 2% 的质押收益，属游戏+Ponzi 模式，不在收录范围。）, @tectonicxyz（后量子加密基础设施公司，发的是行业科普与合规动态，非加密打新项目。）, @stencil_labs（开发工具/终端公司，已宣布加入 fal（被收购），属基础设施，非打新。）, @bloklakecom（链上数据分析/API 工具的博客与看板号，属基础设施，无代币或发行预告。）, @monketrade_（新闻交易与预测市场终端，属交易基础设施，且官号零推文、无发行信号。）, @ProprXYZ（已成规模的 prop firm（Hyperliquid/Polymarket 资助交易），推文均为圣诞促销与榜单，非早期打新。）, @sbs0x（个人交易员/KOL 号（2021 年建号、2338 条推文），只聊 $GOOG/$ANT/$WLD 行情，非项目官方号。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3298)：ufNext=747, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['GO盘']
