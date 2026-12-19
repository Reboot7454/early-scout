# RESULT R3221

- 时间：2026-12-20 05:58 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 43（SmartFollow 17、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 0、五核心栏 KW 0、Mentions 0 + 候选复核 20）
- GetXAPI: balance_total 126.992 -> 126.945 | spendUsdEst≈0.0410
- smartFollow: {"calls": 17, "newHits": 4, "errors": 1}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 14 -> 64 (kept=50)
- laneReads: {"LayerZero": false, "Tape/电路": false, "GIWA": false, "DogeEVM": false, "BTC": false, "Starknet": false, "kwCore_打新": false, "kwCore_挖矿": false, "kwCore_台子/Meme": false, "kwCore_CAS20": false, "kwCore_GO盘": false, "kwCore_Elysium": false}
- keywordPromoted=0 nonNft=0 | keywordSentToDs=0 | nonKwSentToDs=10 (probed=14)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 | dsFallback=false
- docsSynced: true (candidates=417, bytes=2946292)

## 新收录 (0 张)

- 无新增收录

## 观察 / 拒绝

- watch (1): @opencomputent（这是极早期项目官号（创建于2026-12-05，tw仅38条），但已发币上线DEX，并且属于AI基础设施平台，不符合极早期仍可参与的打新标准。）
- reject (9): @Amu6669（这是一个交易所大使兼KOL的个人号，内容主要是推广交易活动和返佣链接，并非项目官方推特。）, @0xBANDAL（这是Monad、Backpack社区成员的个人号，几乎全部是转推和闲聊，没有项目方官方预告。）, @alteperfect（这是NFT交易者兼KOL的个人号，内容以足球观赛和二级市场闲聊为主，没有项目方的官方预告。）, @Ojboy2001（这是Web3研究员兼KOL的个人号，内容为多项目推广（meetmotes、SurferX等），并非项目自己的官方推特。）, @protap67（该账号是参与NFT抽奖的KOL个人号，内容全为与其他账号合作的GTD giveaway，并非项目方官号。）, @mihalisdefi801（该账号是交易者兼CM个人号，内容为GTD抽奖和二级市场晒单，没有项目 oficial 的预告。）, @mcquonalds（这是早已发币的Meme项目官号，官号简介自带$MCQ合约，且项目创建于2026-09，不符合极早期、仍可参与的要求。）, @A_cRyPtIc_one（这是寻找早期Alpha的个人KOL号，内容为转发或介绍他人项目（FlipBananaRH、PlayIdleAcres、Inkubit等），并非项目自己的官方推特。）, @gtfu_n_grind（这是发起Spaces活动和抽奖的社区个人号，发布的是多个项目的抽奖合作，并非项目官方推特。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3222)：ufNext=64, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['台子/Meme']
