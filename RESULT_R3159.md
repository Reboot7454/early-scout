# RESULT R3159

- 时间：2026-12-18 22:59 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 41（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 0、五核心栏 KW 0、Mentions 0 + 候选复核 20）
- GetXAPI: balance_total 131.915 -> 131.871 | spendUsdEst≈0.0390
- smartFollow: {"calls": 18, "newHits": 4, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 31 -> 81 (kept=50)
- laneReads: {"LayerZero": false, "Tape/电路": false, "GIWA": false, "DogeEVM": false, "BTC": false, "Starknet": false, "kwCore_打新": false, "kwCore_挖矿": false, "kwCore_台子/Meme": false, "kwCore_CAS20": false, "kwCore_GO盘": false, "kwCore_Elysium": false}
- keywordPromoted=0 nonNft=0 | keywordSentToDs=0 | nonKwSentToDs=10 (probed=11)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 | dsFallback=false
- docsSynced: true (candidates=429, bytes=2933175)

## 新收录 (1 张)

- hoodopsnft｜HoodOps｜@hoodopsNFT｜打新｜focus:false｜links.x=https://x.com/hoodopsNFT｜2026-12-10 当日新建的 NFT 叙事项目官号，bio 已给出完整世界观与角色，尚无 mint、仍处最早期可参与阶段。

## 观察 / 拒绝

- watch (3): @ScrapCage（极新账号但 0 推文、无官网，仅 bio 提到 @inkonchain，暂无可参与机制或项目定位，先观察。）, @oonacompany（0 推文、无官网，bio 仅写「human company」，项目性质与参与方式完全不明，先观察。）, @BARRIERest2026（2026-12-09 新建、0 推文、无官网，bio 仅「barrier-ing things」，暂无项目定位或预告，列观察。）
- reject (6): @Too_Much_Tuna69（个人交易者/喊单号，只讨论已发币的 $gSPEED、goblintown，无自有项目，非官方发号。）, @Lo0kingF0rward（2014 年老账号，全为转推无原创，仅有 fomo.family 个人资料页，属个人号。）, @roboclawbot（bio 自称 @openclaw 的 Bot Staff 成员，属机器人/基础设施类账号，无自有项目与官网。）, @MazeOfGains（为既有游戏项目（Maze of Gains）官号，正迁移到 Ink 重开，属游戏/老项目，不在收录范围。）, @playwarband（游戏已上线、$WARBAND 已发币并公布合约地址、已开提币与锁仓，属已发币上线的游戏项目。）, @Duskland_sol（Solana P2E 游戏已「We are live」上线并公布 CA，属已发币上线的游戏项目。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3160)：ufNext=81, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['打新']
