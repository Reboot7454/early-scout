# RESULT R3296

- 时间：2026-12-21 19:30 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 43（SmartFollow 17、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 1、五核心栏 KW 0、Mentions 0 + 候选复核 20）
- GetXAPI: balance_total 121.449 -> 121.4 | spendUsdEst≈0.0410
- smartFollow: {"calls": 17, "newHits": 0, "errors": 1}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 647 -> 697 (kept=50)
- laneReads: {"LayerZero": false, "Tape/电路": false, "GIWA": false, "DogeEVM": false, "BTC": false, "Starknet": true, "kwCore_打新": false, "kwCore_挖矿": false, "kwCore_台子/Meme": false, "kwCore_CAS20": false, "kwCore_GO盘": false, "kwCore_Elysium": false}
- keywordPromoted=0 nonNft=0 | keywordSentToDs=0 | nonKwSentToDs=10 (probed=11)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 | dsFallback=false
- docsSynced: true (candidates=369, bytes=2895902)

## 新收录 (1 张)

- inkchadtoken｜Inkchad｜@inkchadtoken｜台子/Meme｜focus:false｜links.x=https://x.com/inkchadtoken｜极早期官号（tw=9、fwing=9），有独立官网和多条配图预热，定位 Ink 链 @inkonchain 叙事 meme，无 mint 钟点仍按要求收录。

## 观察 / 拒绝

- watch (1): @pebblecityworld（官号 0 条推文、未发布任何预告或 mint 信息，仅 bio/loc 指向 Ink 链 1515 枚 Pebble，暂列观察。）
- reject (8): @tectonicxyz（量子安全加密的科普/新闻号，内容为行业资讯与 newsletter，无代币、预售或 mint 动作。）, @stencil_labs（开发者终端/工具产品号，已加入 @fal，属基础设施且无代币或预售，非打新范畴。）, @bloklakecom（链上数据分析与 API 产品号，推文为 USDC/USDG 数据示例，无代币发行或预售参与入口。）, @monketrade_（新闻交易/预测市场终端产品，账号 0 推、无代币或预售线索，且已非新项目。）, @ProprXYZ（已运营的 prop firm（$7.5M+ 收入、$5M+ 出金），推文为圣诞促销抽奖，非极早期打新。）, @sbs0x（个人 KOL 号，推文为 $wld/$ant 等行情观点，无项目官方发行信息。）, @gainers_top（推广/返佣类营销号，推文为 @HandlesLink、@Cere_Bree 等项目软广，非官方项目号。）, @IamVeeraa_（AI/Web3 个人 KOL，推文为 AI 工具返佣链接与资讯，无项目官方打新信息。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3297)：ufNext=697, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['台子/Meme']
