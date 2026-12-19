# RESULT R3211

- 时间：2026-12-20 00:59 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 42（SmartFollow 17、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 0、五核心栏 KW 0、Mentions 0 + 候选复核 20）
- GetXAPI: balance_total 128.07 -> 128.024 | spendUsdEst≈0.0400
- smartFollow: {"calls": 17, "newHits": 2, "errors": 1}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2631 -> 2681 (kept=50)
- laneReads: {"LayerZero": false, "Tape/电路": false, "GIWA": false, "DogeEVM": false, "BTC": false, "Starknet": false, "kwCore_打新": false, "kwCore_挖矿": false, "kwCore_台子/Meme": false, "kwCore_CAS20": false, "kwCore_GO盘": false, "kwCore_Elysium": false}
- keywordPromoted=0 nonNft=0 | keywordSentToDs=0 | nonKwSentToDs=10 (probed=13)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 | dsFallback=false
- docsSynced: true (candidates=418, bytes=2945151)

## 新收录 (0 张)

- 无新增收录

## 观察 / 拒绝

- watch (3): @dmlsyndicate（该账号自述为 alpha 聚合号，时间线全部是替合作方 NFT 集合发预告（free mint/TBA），没有自有项目的铸造或参与入口。）, @UseArtisan（Artisan Cash 是面向美国居民的加密账单支付应用，已开放 beta 和注册入口，但没有任何代币、mint 或积分发行公告，暂列观察。）, @Kyotoplacet0p（该账号有 25 关注，由聪明号追踪到，并使用隐语、只有少量图片内容（"Genesis"、"Black engine"），没有官网或可参与入口，暂列观察。）
- reject (7): @joycesticks（科研资助平台 ResearchHub 联创个人号，内容为众筹科研提案，与链上打新无关。）, @GiacomoFenzi（密码学研究者的个人学术账号，发布 FlashProve、形式化数学等研究内容，没有代币或铸造计划。）, @inkatfun（$INKAT 合约已在 hookit.fun 上线并宣布登顶热度第一，属于已发币上线项目。）, @Octos_official（GameFi 平台已有 app、小游戏和积分体系，路线图内的代币或交付被推迟到 1 月，属于游戏或基础设施类，不予收录。）, @0xsubugatai（Kraken Pro 员工的个人账号，发布日常和产品 UI 讨论，没有项目发行或参与入口。）, @cigsafterr_（该账号是 KOL 个人号，推文内容是为第三方项目（Quantinks、Nylum 等）做 GTD 白名单抽奖，不是项目官号。）, @just_zazi（个人生活与转发账号（6.2 万推文），仅转发他人 whitelist 活动，不是项目官方推特。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3212)：ufNext=2681, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['台子/Meme']
