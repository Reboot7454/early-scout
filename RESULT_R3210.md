# RESULT R3210

- 时间：2026-12-20 00:29 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 43（SmartFollow 17、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 0、五核心栏 KW 0、Mentions 0 + 候选复核 20）
- GetXAPI: balance_total 128.119 -> 128.074 | spendUsdEst≈0.0410
- smartFollow: {"calls": 17, "newHits": 3, "errors": 1}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2581 -> 2631 (kept=50)
- laneReads: {"LayerZero": false, "Tape/电路": false, "GIWA": false, "DogeEVM": false, "BTC": false, "Starknet": false, "kwCore_打新": false, "kwCore_挖矿": false, "kwCore_台子/Meme": false, "kwCore_CAS20": false, "kwCore_GO盘": false, "kwCore_Elysium": false}
- keywordPromoted=0 nonNft=0 | keywordSentToDs=0 | nonKwSentToDs=10 (probed=14)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 | dsFallback=false
- docsSynced: true (candidates=418, bytes=2944960)

## 新收录 (0 张)

- 无新增收录

## 观察 / 拒绝

- watch (2): @goblinverse（Discord #alpha-1 捕获但账号 0 推文、1 关注、无简介无官网，官号未发任何预告，无法核实，仅列观察。）, @dmlsyndicate（本质上是一个 alpha 合作撮合号，反复转述他人 NFT 合集的 free mint/TBA，自身不发行、不公布钟点，先列观察。）
- reject (8): @nadoHQ（Nado 永续/现货交易所已上线运营，Points 计划已于 11 月 12 日结束，不属极早期仍可参与的新盘。）, @gravityads（AI 广告网络创业公司（旧金山招人、办线下活动），非加密打新/发射类项目。）, @inkatfun（已在 hookit.fun 发币上线交易并自报登顶热榜，属已发币上线项目，不满足极早期仍可参与。）, @Octos_official（GameFi 平台已上线运营迷你游戏、积分与大使计划，属游戏/基础设施且非极早期，按规则不收。）, @0xsubugatai（Kraken Pro 团队成员的个人号，内容是个人吐槽与开发日常，无项目官方发行信息。）, @cigsafterr_（KOL 个人号（近 5000 推、发 10x GTD 抽奖与他家项目推荐），非项目官方推特。）, @Kyotoplacet0p（25 关注的私人碎念号，无项目定位、无官网、无参与入口，仅偶尔贴图，无法认定为项目官号。）, @just_zazi（6.2 万推的个人生活/转推号，仅转述他人白名单，非项目官方推特。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3211)：ufNext=2631, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['挖矿']
