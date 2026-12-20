# RESULT R3264

- 时间：2026-12-21 03:28 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 46（SmartFollow 17、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 0、五核心栏 KW 0、Mentions 0 + 候选复核 20）
- GetXAPI: balance_total 123.944 -> 123.894 | spendUsdEst≈0.0440
- smartFollow: {"calls": 17, "newHits": 1, "errors": 1}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2164 -> 2214 (kept=50)
- laneReads: {"LayerZero": false, "Tape/电路": false, "GIWA": false, "DogeEVM": false, "BTC": false, "Starknet": false, "kwCore_打新": false, "kwCore_挖矿": false, "kwCore_台子/Meme": false, "kwCore_CAS20": false, "kwCore_GO盘": false, "kwCore_Elysium": false}
- keywordPromoted=0 nonNft=0 | keywordSentToDs=0 | nonKwSentToDs=10 (probed=13)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 | dsFallback=false
- docsSynced: true (candidates=389, bytes=2916290)

## 新收录 (2 张)

- 0xknomad｜Knomad / WOBBLINS｜@0xKnomad｜打新｜focus:false｜links.x=https://x.com/0xKnomad｜官号发布新NFT系列WOBBLINS预告视频，1,555枚算法生成，仍处coming soon可参与阶段。
- aerohoodclub｜Aerohood｜@AerohoodClub｜打新｜focus:false｜links.x=https://x.com/AerohoodClub｜官方公布12月23日免费mint时间表，GTD表单已开放，3,333枚BNB链NFT仍可参与。

## 观察 / 拒绝

- watch (0): 无
- reject (8): @catznfa（个人KOL/交易员账号，不是项目官方号，也没有自有打新项目。）, @LooperLands（老牌链游项目，已上线运行，当前推文为抽奖与地图更新，不是极早期打新。）, @runeworldfun（多人在线RPG游戏，已开服并有代币线索，按规则游戏不收且非未开盘打新。）, @Inkintosh（项目已发币上线并在swap交易，当前推文为持币抽奖/喊单，不属于未开盘极早期打新。）, @marksoares（个人账号，讨论AI监管与affuture.org，不是项目官号，无打新事件。）, @kobler_official（Bitget EU COO个人账号，发布行业新闻点评，不是新项目官号。）, @imagineagi（YC F25 AI内容代理公司，2025年已Launch，非加密打新且已上线。）, @zanarchy15（个人Web3健身/游戏动漫账号，参与第三方项目GTD，不是项目官方号。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3265)：ufNext=2214, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['打新']
