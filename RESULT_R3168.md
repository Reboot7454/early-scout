# RESULT R3168

- 时间：2026-12-19 03:29 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 59（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 1、五核心栏 KW 0、Mentions 1 + 候选复核 26）
- GetXAPI: balance_total 131.361 -> 131.301 | spendUsdEst≈0.0570
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 481 -> 531 (kept=50)
- laneReads: {"LayerZero": false, "Tape/电路": false, "GIWA": false, "DogeEVM": false, "BTC": false, "Starknet": true, "kwCore_打新": false, "kwCore_挖矿": false, "kwCore_台子/Meme": false, "kwCore_CAS20": false, "kwCore_GO盘": false, "kwCore_Elysium": false}
- keywordPromoted=3 nonNft=3 | keywordSentToDs=3 | nonKwSentToDs=10 (probed=22)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=3 | dsFallback=false
- docsSynced: true (candidates=445, bytes=2968251)

## 新收录 (0 张)

- 无新增收录

## 观察 / 拒绝

- watch (0): 无
- reject (13): @andrasimely（这是创始人个人账号，不是项目官方账号，因此不收录。）, @ecdlpio（AI 协作研究平台，专注于破解 ECDLP，属于研究基础设施，不是打新或代币项目。）, @Nnewi_City（这是尼日利亚地方新闻媒体账号，与加密打新完全无关。）, @Letta_AI（这是已运营两年的 AI 智能体基础设施公司，属于老项目或基础设施，不收录。）, @scufffd（这是个人开发者账号，PULSE 代币已上线交易，不是项目官方账号。）, @pulselpsolana（PULSE 代币已于 12-18 发币上线并被交易，属于已上线项目，不收录。）, @NoirStarkHQ（这是 Starknet 暗池基础设施项目，$NOIRSTARK 已发币并持续销毁，属于已上线项目，不收录。）, @GirntAI（这是面向交易者的 GPU 计算基础设施，$GRNT 已发币上线，属于已上线基础设施，不收录。）, @KarmaWallet_Eco（这是链上信号或研究型 KOL 账号，并非项目官方账号，也没有自身打新动作。）, @Rivaly_fun（$RIVALY 已在 Montra/Elysium 发币上线数小时，属于已发币上线项目，不收录。）, @spinor_（个人观点号（自称 @montraXYZ/@cashcat_token 团队成员），只发生态评论无任何官号预告或可参与动作，按个人号不收。）, @StarknetGaming（社区自营 Starknet 链游/游戏聚合号，Proofy: Q-Day 是免费无钱包小游戏（游戏不收），非代币或铸造首发。）, @mempoolsurfer（个人开发者号，hyperdrive 是把 Solidity 编译到 Starknet 的开源工具（基础设施），无代币/铸造/白名单，按规则不收。）
- 404/失效 (2): @MaskHood_, @xlayer
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3169)：ufNext=531, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['Elysium']
