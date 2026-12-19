# RESULT R3222

- 时间：2026-12-20 06:29 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 41（SmartFollow 17、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 0、五核心栏 KW 0、Mentions 0 + 候选复核 20）
- GetXAPI: balance_total 126.945 -> 126.901 | spendUsdEst≈0.0390
- smartFollow: {"calls": 17, "newHits": 2, "errors": 1}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 64 -> 114 (kept=50)
- laneReads: {"LayerZero": false, "Tape/电路": false, "GIWA": false, "DogeEVM": false, "BTC": false, "Starknet": false, "kwCore_打新": false, "kwCore_挖矿": false, "kwCore_台子/Meme": false, "kwCore_CAS20": false, "kwCore_GO盘": false, "kwCore_Elysium": false}
- keywordPromoted=0 nonNft=0 | keywordSentToDs=0 | nonKwSentToDs=10 (probed=12)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 | dsFallback=false
- docsSynced: true (candidates=417, bytes=2946469)

## 新收录 (0 张)

- 无新增收录

## 观察 / 拒绝

- watch (0): 无
- reject (10): @useEnvoy（AI 发射台已上线运行，$ENVOY 已发行并完成回购，属已发币上线项目，不属于极早期可参与的机会。）, @wormandwalnut（这是一个长期发布 Midjourney 艺术图片的账号，既没有官网，也没有 mint 或代币信息的线索，不属于打新项目。）, @protap67（这是一个互相合作的抽奖 KOL 账号，主要为其他项目转发 GTD 抽奖；其账号本身不是任何项目的官方账号。）, @mihalisdefi801（这是一个由交易员和 CM（社区经理）运营的 KOL 账号，发布内容主要是抽奖以及与第三方项目的合作，不是项目自身的官方账号。）, @mcquonalds（这是 Ink 链上的 meme 币 $MCQ；其合约已部署并公开流通，属于已发币上线项目。）, @A_cRyPtIc_one（这是一个 NFT 早期发现和抽奖类 KOL 账号，发帖内容都是第三方项目的介绍，其自身不是项目官方账号。）, @gtfu_n_grind（这是一个举办 Space 和联合抽奖活动的品牌账号，主要替其他项目发放白名单，其自身不是项目官方账号，也没有代币或发行计划。）, @BigmanOGxt（这是一个每日汇总链上 mint 信息的 KOL 账号，发布内容为第三方项目抽奖与评测，其自身不是项目官方账号。）, @ar15ink（这是 Ink 链开发者的个人账号，只有零散的短句，没有任何项目官网定位、mint 或代币预告，不构成项目官方账号。）, @Voice1258383（这是中文个人短线交易日记账号，记录盈亏和心态，既不是任何项目的官方账号，也不是打新机会。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3223)：ufNext=114, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['GO盘']
