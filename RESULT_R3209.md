# RESULT R3209

- 时间：2026-12-19 23:58 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 41（SmartFollow 17、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 0、五核心栏 KW 0、Mentions 0 + 候选复核 18）
- GetXAPI: balance_total 128.173 -> 128.124 | spendUsdEst≈0.0390
- smartFollow: {"calls": 17, "newHits": 2, "errors": 1}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2531 -> 2581 (kept=50)
- laneReads: {"LayerZero": false, "Tape/电路": false, "GIWA": false, "DogeEVM": false, "BTC": false, "Starknet": false, "kwCore_打新": false, "kwCore_挖矿": false, "kwCore_台子/Meme": false, "kwCore_CAS20": false, "kwCore_GO盘": false, "kwCore_Elysium": false}
- keywordPromoted=0 nonNft=0 | keywordSentToDs=0 | nonKwSentToDs=9 (probed=13)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=9 | dsFallback=false
- docsSynced: true (candidates=418, bytes=2944754)

## 新收录 (1 张)

- perpcity｜Perp City｜@perpcity｜打新｜focus:false｜links.x=https://x.com/perpcity｜Arbitrum 官号宣布永续交易上线，并开放早期访问和 $45 万预发布赛，项目仍可参与，且处于早期。

## 观察 / 拒绝

- watch (1): @goblinverse（该账号仅有 1 个关注者、0 条推文，无官网和简介，仅出现在 Discord #alpha-1 频道，无法验证项目是否真实，因此先列入观察，不建立新卡。）
- reject (7): @dmlsyndicate（该账号是聚合他人 NFT 白名单合作信息的 alpha/KOL 社群账号，由 @dmlxbt 个人主导，不是项目官方主体。）, @inkatfun（$INKAT 已在 hookit.fun 上线并发币，并登上趋势榜第一，属于已上线代币。）, @Octos_official（该账号是 GameFi 基建平台，产品、积分体系和路线图已经上线，属于游戏加基础设施，没有可参与的极早期打新入口。）, @0xsubugatai（该账号是 Kraken Pro 员工个人账号，发布的是个人观点，并非项目官方账号。）, @Kyotoplacet0p（该账号只有 25 个关注者，推文内容多为意识流或玄学式，且没有官网、项目和任何 mint 预告，无法确认其为项目官方账号。）, @just_zazi（该账号是发推 6.2 万条的个人/KOL 账号，内容只是参与他人项目的白名单，不是项目方。）, @saprmarks（该账号是 Anthropic 安全研究员 Samuel Marks 的个人账号，讨论 AI 安全政策，与加密打新无关。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3210)：ufNext=2581, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['打新']
