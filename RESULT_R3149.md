# RESULT R3149

- 时间：2026-12-18 17:59 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 68（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 1、五核心栏 KW 0、Mentions 0 + 候选复核 34）
- GetXAPI: balance_total 132.44 -> 132.373 | spendUsdEst≈0.0660
- smartFollow: {"calls": 18, "newHits": 1, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2648 -> 2698 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": false, "GIWA": false, "DogeEVM": false, "BTC": false, "Starknet": false, "kwCore_打新": false, "kwCore_挖矿": false, "kwCore_台子/Meme": false, "kwCore_CAS20": false, "kwCore_GO盘": false, "kwCore_Elysium": false}
- keywordPromoted=5 nonNft=5 | keywordSentToDs=7 | nonKwSentToDs=10 (probed=28)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=7 | dsFallback=false
- docsSynced: true (candidates=435, bytes=2939738)

## 新收录 (1 张)

- arenalaunchpvp｜Arena Launch｜@ArenaLaunchPVP｜台子/Meme｜focus:false｜links.x=https://x.com/ArenaLaunchPVP｜极早期（143 粉、2026-11 建号）的 omnichain 发射台/交易终端，官号自述已支持六条链并预告 LayerZero Zero 新币 feed，仍处早期可参与阶段。

## 观察 / 拒绝

- watch (2): @orisondev（极早期官方号并有独立官网，但 0 条推文、无任何预告或参与信息，仅列 watch 待官号发声。）, @PRH_Labs（极早期官方号有官网与「Tokenized culture」定位，但 0 条推文、无任何参与信息，暂列 watch。）
- reject (14): @ThalexGlobal（2020 年创建的老牌衍生品交易所，产品已上线，不属于极早期打新项目。）, @MazeOfGains（已上线可玩的链游（Onchain Heroes 迷宫），按规则游戏类不收。）, @SlaterHeil（个人账号（KAST 增长负责人），非项目官方号，无打新动作。）, @mhizzy_bby（个人 KOL 账号，推文为 Gm/Gn 日常，无项目发行或参与入口。）, @Crypto_Nerrd2（个人 KOL 号，内容为喊单已发币 meme（$ETCHY 等），非项目官方与早期发行。）, @fiatovershadow（个人账号仅一条 pump.fun 已发币喊单，非项目官方或早期发行。）, @LeeJacobs（Long Journey Ventures 投资人个人号，非项目官方，无打新信息。）, @H1G3GMGN（个人开发者号，发布自研 GMGN 钱包提醒插件，非项目官方且无代币发行。）, @perptools（已上线运营的永续合约 DEX（DEXTools 官方），Season 2 积分已在进行中，属成熟老项目而非极早期、仍可参与的新发项目。）, @flarememecoins（Flare 生态的 meme 币核查/数据播报号，只输出持仓、锁仓、TVL 等资讯，本身不是可参与的新发项目。）, @ApyPulsePro（DeFi 收益率/TVL 智能分析资讯号，内容为自动生成报告，无任何新币发布或可参与早期机会。）, @AcrossPro（仅 3 粉、0 推文、无简介无官网的空壳号，无法确认任何项目身份或可参与内容。）, @FlareDevHub（Flare 官方开发者生态号，发布 FCC/TEE 等基础设施进展，属官方基础设施宣传号而非打新项目。）, @Firelightfi（已在 Flare 主网运营的 DeFi 保护层协议（stXRP 质押 APR、TVL 数千万美元），Sentora 孵化成熟项目，非极早期。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3150)：ufNext=2698, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['打新']
