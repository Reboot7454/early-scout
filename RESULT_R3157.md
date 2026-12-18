# RESULT R3157

- 时间：2026-12-18 22:05 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 44（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 0、五核心栏 KW 0、Mentions 0 + 候选复核 20）
- GetXAPI: balance_total 132.014 -> 131.969 | spendUsdEst≈0.0420
- smartFollow: {"calls": 18, "newHits": 2, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 3048 -> 3098 (kept=50)
- laneReads: {"LayerZero": false, "Tape/电路": false, "GIWA": false, "DogeEVM": false, "BTC": false, "Starknet": false, "kwCore_打新": false, "kwCore_挖矿": false, "kwCore_台子/Meme": false, "kwCore_CAS20": false, "kwCore_GO盘": false, "kwCore_Elysium": false}
- keywordPromoted=0 nonNft=0 | keywordSentToDs=0 | nonKwSentToDs=10 (probed=14)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 | dsFallback=false
- docsSynced: true (candidates=429, bytes=2932960)

## 新收录 (1 张)

- quantinks｜QuantInk｜@Quantinks｜打新｜focus:false｜links.x=https://x.com/Quantinks｜极早期官号（tw=1、fwing=1）官网+白名单链接+视频预告 4444 个量子电脑 NFT 上线 Ink，仍可参与白名单

## 观察 / 拒绝

- watch (0): 无
- reject (9): @RonGabrisko3（Databricks 高管个人号，只是入职/公司业绩分享，非打新项目官号）, @MazeOfGains（链游 GameFi 项目（迁移至 Ink 重启），游戏类按门槛不收录）, @playwarband（Solana 链游已上线并已发币 $WARBAND、开放提现，属已发币游戏项目）, @Duskland_sol（P2E PvP 链游已「live」且公布 CA 已发币，游戏类不收）, @btcbigshort（中文交易员个人号，内容为复盘与行情观点，非项目官号）, @0xStorm（个人 Meme/KOL 号，相关 pump 代币早已发行，非极早期可参与项目）, @ThalexGlobal（2020 年成立的老牌期权/期货交易所，非极早期打新）, @HyperionDeFi（美股上市 Hyperliquid DAT 公司（$HYPD），已上市老项目，非极早期打新）, @ScalpingX（行情分析与信号类 KOL 号，无项目发行信息）
- 404/失效 (4): @ScrapCage, @hoodopsNFT, @oonacompany, @BARRIERest2026
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3158)：ufNext=3098, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['GO盘']
