# RESULT R3258

- 时间：2026-12-21 00:29 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 50（SmartFollow 17、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 0、五核心栏 KW 0、Mentions 1 + 候选复核 18）
- GetXAPI: balance_total 124.376 -> 124.321 | spendUsdEst≈0.0480
- smartFollow: {"calls": 17, "newHits": 2, "errors": 1}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1864 -> 1914 (kept=50)
- laneReads: {"LayerZero": false, "Tape/电路": false, "GIWA": false, "DogeEVM": false, "BTC": false, "Starknet": false, "kwCore_打新": false, "kwCore_挖矿": false, "kwCore_台子/Meme": false, "kwCore_CAS20": false, "kwCore_GO盘": false, "kwCore_Elysium": false}
- keywordPromoted=2 nonNft=0 | keywordSentToDs=2 | nonKwSentToDs=7 (probed=19)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=9 | dsFallback=false
- docsSynced: true (candidates=398, bytes=2927071)

## 新收录 (3 张)

- qtcatfun｜Quantum Cat｜@QTCATfun｜打新｜focus:false｜links.x=https://x.com/QTCATfun｜极早期官号（2026-10 创建、tw=4）发布 Base 主题视频预告，被 SmartFollow 捕获；虽无 mint 钟点，按新规仍收录
- vein-eth｜Vein｜@Vein_ETH｜打新｜focus:false｜links.x=https://x.com/Vein_ETH｜官号 tw=3、fwing=1，连发「Coming soon on Ethereum」视频与图片预告，官网与 OpenSea 集合已就绪，仍可参与
- upside-max｜Upside｜@upside_max｜打新｜focus:false｜links.x=https://x.com/upside_max｜官号宣布 Upside Arena devnet 交易赛 12-15 开放注册、免费测试期、5 万 USDC 奖池，仍可参与且被 #alpha-1 捕获

## 观察 / 拒绝

- watch (1): @gmi_fun（Solana gacha 游戏官号，tw=0、无任何 mint/预售预告，游戏类本不收，列观察待出现预告再判）
- reject (5): @Ugbuericsam（个人 KOL/撰稿号（2.4 万推、Substack 主笔、@gamegainsdotgg），非项目官号）, @ultimateoba1（个人号：20 条中 19 条转推，仅 1 条无内容链接，无官网、无简介、无项目定位）, @zanarchy15（个人撸毛/参与号（16 粉、bio 为个人描述），推文全为 Cashmere、PicklePals 等他人项目互动，非官号）, @OrdDropz（2025-11 成立的老 Ordinals 发射台（1 万+ 推、多为转推），近期仅推广他方 BTC LAND 拍卖，非极早期新标的）, @xlayer（2014 年注册的空壳号：0 推、0 粉、无简介无官网，无法确认为项目官号，仅 WatchLink 提及）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3259)：ufNext=1914, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['Elysium']
