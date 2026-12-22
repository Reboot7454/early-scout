# RESULT R3321

- 时间：2026-12-22 08:01 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 60（SmartFollow 17、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 1、五核心栏 KW 1、Mentions 0 + 候选复核 26）
- GetXAPI: balance_total 119.817 -> 119.747 | spendUsdEst≈0.0580
- smartFollow: {"calls": 17, "newHits": 2, "errors": 1}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1897 -> 1947 (kept=50)
- laneReads: {"LayerZero": false, "Tape/电路": false, "GIWA": false, "DogeEVM": false, "BTC": true, "Starknet": false, "kwCore_打新": false, "kwCore_挖矿": true, "kwCore_台子/Meme": false, "kwCore_CAS20": false, "kwCore_GO盘": false, "kwCore_Elysium": false}
- keywordPromoted=6 nonNft=3 | keywordSentToDs=3 | nonKwSentToDs=10 (probed=20)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=3 | dsFallback=false
- docsSynced: true (candidates=355, bytes=2878817)

## 新收录 (1 张)

- classicmine｜Classicmine｜@Classicmine｜台子/Meme｜focus:false｜links.x=https://x.com/Classicmine｜官号刚上线（12-22 新建、tw 7 条、fol 1），官网 classicmine.fun 与 CA 均在，是首个用 SOLC 挖 BTC 的发射台，可立即进场，符合极早期且仍可参与两条门槛。

## 观察 / 拒绝

- watch (1): @xlayer（官号 0 条推文、无简介无官网，仅被第三方 @Swornfund 的 WatchLink 提及，项目方自己未发声，先列观察。）
- reject (11): @donovanchoy（个人KOL/投资人账号（@sanctumso、前Blockworks），仅有行业观点评论，无项目自营官号或任何开盘预告。）, @girlnamednisa（个人生活/音乐派对闲聊账号，17粉，无任何项目或代币相关内容。）, @CaptainChiotte（时间线20条全为转推、官号原创为0，个人degen账号，无任何自有项目输出。）, @r_a_b_z（艺术家个人号推广其Pixelateids NFT（已上二级市场、编号3550已完成铸造），非极早期、已上线项目。）, @eliasmufa（Collide Capital投资人的个人思考号，内容为AI/算力评论与招聘，无项目或代币动作。）, @Vechki（个人Web3/社媒KOL号，内容为Telegram教程与「GPT-6.3免费6个月」可疑推广链接，无自营项目，风险高。）, @BlackRockBase_（12-19新造号（76粉/7关注），借用贝莱德品牌名在Base上推广$BlackRock代币且CA已公开交易，属高风险冒充型已发币账号。）, @orbie_robot（开源家庭机器人硬件项目（peaq上数据网络），属硬件/基础设施方向，无代币发行或可参与的极早期额度。）, @poweruserlg（个人AI安全/Claude研究者账号，内容全为模型观点与截图，无项目、无发行。）, @hyperagentapp（AI SaaS公司官号（hyperagent.com，「Hire AI coworkers」），1.2万粉成熟产品，无代币/空投/早期参与入口。）, @kiirocoin（2023 年就存在的老隐私 PoW/PoS 链，已上线多年且在做减半预告与质押 v2 迁移，非极早期新发行项目。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3322)：ufNext=1947, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['台子/Meme']
