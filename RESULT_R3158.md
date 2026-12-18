# RESULT R3158

- 时间：2026-12-18 22:29 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 47（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 2、ThinWatch 批量 19、六薄栏独立 KW 0、五核心栏 KW 0、Mentions 0 + 候选复核 18）
- GetXAPI: balance_total 131.966 -> 131.915 | spendUsdEst≈0.0450
- smartFollow: {"calls": 18, "newHits": 7, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 3098 -> 31 (kept=50)
- laneReads: {"LayerZero": false, "Tape/电路": false, "GIWA": false, "DogeEVM": false, "BTC": false, "Starknet": false, "kwCore_打新": false, "kwCore_挖矿": false, "kwCore_台子/Meme": false, "kwCore_CAS20": false, "kwCore_GO盘": false, "kwCore_Elysium": false}
- keywordPromoted=0 nonNft=0 | keywordSentToDs=0 | nonKwSentToDs=9 (probed=18)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=9 | dsFallback=false
- docsSynced: true (candidates=429, bytes=2933122)

## 新收录 (0 张)

- 无新增收录

## 观察 / 拒绝

- watch (0): 无
- reject (9): @Cayden970207（个人开发者/AI内容号（自称Building weird AI stuff），非项目官号且无打新或代币发行预告，属个人号不收。）, @SuperVegaXYZ（链上期权交易平台，产品已上线运营并持续加新市场，属已上线产品而非极早期待参与项目。）, @MazeOfGains（链游（Maze of Gains/Onchain Heroes 生态）项目，游戏类不收，且已迁移至 Ink 继续运营非新发行。）, @playwarband（链游且 $WARBAND 已在 pump.fun 发币上线、提现已开放，属游戏+已发币上线，两项均不收。）, @Duskland_sol（3D 多人 P2E 游戏，已宣称 live 并公布 CA，属游戏+已发币上线，不收。）, @btcbigshort（个人交易KOL/博主号，内容为行情与心态点评，非项目官号且无打新预告，个人号不收。）, @0xStorm（个人 KOL/meme 社区号，推文多为喊单转推（NEET），非项目官方且相关代币已上线，个人号不收。）, @ThalexGlobal（2020年成立的老牌加密期权/期货交易所，属老项目且非极早期，不收。）, @HyperionDeFi（美股上市公司（$HYPD/Hyperliquid 生态 DAT 公司），已公开上市并运营多个季度，属老项目与合规证券，不收。）
- 404/失效 (4): @ScrapCage, @hoodopsNFT, @oonacompany, @BARRIERest2026
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3159)：ufNext=31, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['Elysium']
