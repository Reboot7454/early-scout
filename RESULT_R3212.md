# RESULT R3212

- 时间：2026-12-20 01:29 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 42（SmartFollow 17、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 0、五核心栏 KW 0、Mentions 0 + 候选复核 20）
- GetXAPI: balance_total 128.019 -> 127.975 | spendUsdEst≈0.0400
- smartFollow: {"calls": 17, "newHits": 5, "errors": 1}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2681 -> 2731 (kept=50)
- laneReads: {"LayerZero": false, "Tape/电路": false, "GIWA": false, "DogeEVM": false, "BTC": false, "Starknet": false, "kwCore_打新": false, "kwCore_挖矿": false, "kwCore_台子/Meme": false, "kwCore_CAS20": false, "kwCore_GO盘": false, "kwCore_Elysium": false}
- keywordPromoted=0 nonNft=0 | keywordSentToDs=0 | nonKwSentToDs=10 (probed=13)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 | dsFallback=false
- docsSynced: true (candidates=417, bytes=2944068)

## 新收录 (1 张)

- blotspread｜BLOT INK｜@blotspread｜打新｜focus:false｜links.x=https://x.com/blotspread｜Ink 链新项目官号，仅 1 条视频预热推文，写有「Something is spreading on Ink. Get early.」并带降落伞 emoji 和 early 入口；符合极早期官号预告收录条件。

## 观察 / 拒绝

- watch (3): @0xmryan（是 Spout Finance 创始人个人号，并非项目官号；提到 waitlist 游戏和上线时奖励，但无具体 mint 时间，先列 watch，等 @spoutfi 官号发声。）, @UseArtisan（产品是 USDC 账单支付，已开 open beta 并有注册链接，但无任何代币、积分或 mint 预告，暂列 watch。）, @launchsumi（Ink 链发射台，SUMI 已发行并回购销毁、18 个币已上线，属已开盘台子，暂列 watch，待其生态新盘再评估。）
- reject (6): @vercel_dev（Vercel 官方开发者账号，属成熟基础设施且已上线，无任何代币或 mint 计划。）, @Octos_official（GameFi 基础设施平台，小游戏已上线运营，OCT 积分只是后续更新，按规则仍属游戏和基础设施，不收录。）, @0xsubugatai（Kraken Pro 成员的个人号，内容是日常吐槽和产品感慨，无任何项目收录要素。）, @cigsafterr_（这是 KOL 个人号，只做第三方项目抽奖和白名单推广；本人并非项目官方账号，不收录。）, @joycesticks（ResearchHub 联创的个人号，内容是关于意识研究的众筹科普，与加密打新无关。）, @GiacomoFenzi（EPFL 博士生个人号，只发密码学和 FlashProve 论文讨论，不是项目官号。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3213)：ufNext=2731, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['GO盘']
