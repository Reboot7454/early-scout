# RESULT R3150

- 时间：2026-12-18 18:29 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 43（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 0、五核心栏 KW 0、Mentions 0 + 候选复核 20）
- GetXAPI: balance_total 132.369 -> 132.324 | spendUsdEst≈0.0410
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2698 -> 2748 (kept=50)
- laneReads: {"LayerZero": false, "Tape/电路": false, "GIWA": false, "DogeEVM": false, "BTC": false, "Starknet": false, "kwCore_打新": false, "kwCore_挖矿": false, "kwCore_台子/Meme": false, "kwCore_CAS20": false, "kwCore_GO盘": false, "kwCore_Elysium": false}
- keywordPromoted=0 nonNft=0 | keywordSentToDs=0 | nonKwSentToDs=10 (probed=13)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 | dsFallback=false
- docsSynced: true (candidates=435, bytes=2939914)

## 新收录 (0 张)

- 无新增收录

## 观察 / 拒绝

- watch (1): @PRH_Labs（官网和 bio 仅称“Tokenized culture / Building @PrimalsRH”，官号 0 条推文、无任何预告，本轮只能列 watch。）
- reject (9): @MazeOfGains（链游 Maze of Gains 迁移到 Ink 后重开，已有玩家和旧资产，属于游戏且不是新打新，按规则不收游戏。）, @SlaterHeil（个人号，本人是 KAST 增长负责人，发推内容是个人观点和求职吐槽，不是项目官号发出的预告。）, @mhizzy_bby（个人 KOL 号，发“Gm CT/Gn CT”等日常内容和自拍视频，无任何项目官号预告。）, @Crypto_Nerrd2（个人 KOL 号（主号被封后另开的号），主要宣传已发行的 $ETCHY、Solana 和 Robinhood 代币，不是项目官号预告。）, @fiatovershadow（原创推文仅 1 条且是 5 月的旧帖，其余 19 条为转推，无任何新项目官方预告。）, @LeeJacobs（Long Journey VC 投资人个人号，内容是基金理念与日常，无项目官方发行预告。）, @H1G3GMGN（个人开发者号，发布自行编写的 GMGN 钱包提醒插件和 API 交流群，既非项目官号，也非代币打新。）, @btcbigshort（中文交易员个人号，分享交易理念与行情观点；“buy it and hold on 4000+ coming soon”是对 BTC 的价格预测，非项目发行预告。）, @0xStorm（NEET 叙事个人号，推广的 pump.fun 代币已于 10 月上线，且主要靠转推，非极早期官号预告。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3151)：ufNext=2748, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['挖矿']
