# RESULT R3314

- 时间：2026-12-22 04:31 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 45（SmartFollow 17、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 0、五核心栏 KW 0、Mentions 0 + 候选复核 22）
- GetXAPI: balance_total 120.274 -> 120.229 | spendUsdEst≈0.0430
- smartFollow: {"calls": 17, "newHits": 0, "errors": 1}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1547 -> 1597 (kept=50)
- laneReads: {"LayerZero": false, "Tape/电路": false, "GIWA": false, "DogeEVM": false, "BTC": false, "Starknet": false, "kwCore_打新": false, "kwCore_挖矿": false, "kwCore_台子/Meme": false, "kwCore_CAS20": false, "kwCore_GO盘": false, "kwCore_Elysium": false}
- keywordPromoted=0 nonNft=0 | keywordSentToDs=1 | nonKwSentToDs=10 (probed=12)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=11 ; deepseek-flash(thinking=True) ok n=1 | dsFallback=false
- docsSynced: true (candidates=361, bytes=2886686)

## 新收录 (0 张)

- 无新增收录

## 观察 / 拒绝

- watch (1): @milo_labs（官方账号 0 条推文、没有简介，只有官网 milolabs.com；官方账号还没有发布任何预告，缺少可参与线索，所以暂时放到观察名单，下一轮再重新判断。）
- reject (11): @hesxbett（在线博彩站已上线运营，推文是 50 次免费旋转促销码和注册返利，并非打新或预售项目，并且涉及赌博风险。）, @0xundess（这是个人打新 KOL 或代打号，已经发了 2073 条推文，只在转发和点评第三方 mint，没有自有项目。）, @OntorWeb（这是个人账号重启，作者自称旧号被封、从 0 重来，没有项目、没有官网，也没有发行预告。）, @pushcreator（官方账号宣布 Push 已经上线，产品是 Web3 和 AI 品牌的创作者分发营销网络，属于已上线的基础设施，没有代币发行或 mint。）, @SuperAppInc（这是旧金山 AI 团队协作产品的官方账号，0 条推文，与加密打新无关，属于基础设施或产品。）, @BlockScholes（这是 2020 年起运营的加密衍生品数据分析机构，已经属于老项目，内容是研报行情，并非早期发行。）, @twilightlabs（这是跨链隐私现金与抵押品流转的底层基础设施团队，只有一句观点和极简推文，没有代币发行或参与入口。）, @natal1e_c（这是个人账号，白天做 VC、晚上做硬件 DIY（开源迷你电脑 Mona），不是项目官方账号。）, @LevelsCommunity（该账号简介只为 Discord 交易群引流，账号有 0 条推文，没有项目、产品或发行机制，属于交易社群，不是打新标的。）, @xlayer（这是 2014 年创建的老账号，有 0 条推文和 58 名关注者，没有官方预告；该名称指向交易所系链的基础设施，并非极早期打新。）, @xlayer（2014年老号、0条推文、无官网无官号预告，无任何仍可参与的极早期打新线索，仅被 WatchLink 挂到观察链上，不符合官方推特+极早期可参与两条门槛。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3315)：ufNext=1597, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['打新']
