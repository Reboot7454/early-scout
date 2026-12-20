# RESULT R3253

- 时间：2026-12-20 21:58 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 89（SmartFollow 17、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 1、五核心栏 KW 2、Mentions 1 + 候选复核 48）
- GetXAPI: balance_total 125.009 -> 124.913 | spendUsdEst≈0.0870
- smartFollow: {"calls": 17, "newHits": 1, "errors": 1}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1614 -> 1664 (kept=50)
- laneReads: {"LayerZero": false, "Tape/电路": false, "GIWA": false, "DogeEVM": false, "BTC": false, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": false, "kwCore_台子/Meme": false, "kwCore_CAS20": true, "kwCore_GO盘": false, "kwCore_Elysium": false}
- keywordPromoted=17 nonNft=12 | keywordSentToDs=14 | nonKwSentToDs=10 (probed=33)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: flash(thinking=True) empty/unparsed (finish=stop) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=404, bytes=2933115)

## 新收录 (2 张)

- toxicsaintsnft｜Toxic Saints｜@ToxicSaintsNft｜打新｜focus:false｜links.x=https://x.com/ToxicSaintsNft｜极早期NFT项目官号，官号确认白名单开放、4,444免费mint 12月25日
- playrhw｜RobinHood Wrestling (RHW)｜@playRHW｜打新｜focus:false｜links.x=https://x.com/playRHW｜官号 2026-12-10 新建、227 粉、新粉仅 3，配独立官网，属 Robinhood 链极早期项目，无具体钟点不构成不收录

## 观察 / 拒绝

- watch (2): @caliofun（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 极早期Elysium发射台，官号已预告代币上币基金机制并参加黑客松，仍处早期。）, @StarkQuanta（命中基础设施/Marketplace 规则兜底转 watch | DS原判: Starknet 官方账号，公开免许可 NFT 发射台已上主网且仍可参与（可发合集或 mint Genesis），虽然缺少开盘钟点，但仍符合收录条件）
- reject (20): @Kennetoshi（个人艺术家/音乐人账号，无项目打新或发射台属性）, @Raiyweb3（KOL/alpha caller 个人号，非项目官方账号）, @TheLastVvder（NFT收藏者个人号，仅转发他人项目抽奖）, @ZaraBennettNFT（推广/抽奖个人号，无自有项目）, @Uthymann（个人日常号，无项目或打新线索）, @CPFClondonft（个人NFT收藏/足球粉丝号，无自有项目）, @MEKU_SI（AI/神经接口研究项目，非加密打新或发射台）, @jlcjak（个人硬件工程师账号，非项目官号）, @Ugbuericsam（个人KOL/写作者，非项目官号）, @abliondotai（已有$ABLION代币并大规模销毁，产品已上线，非极早期打新机会。）, @LuckyEllyClub（2022年老项目，NFT已mint LIVE，非极早期可参与打新。）, @Bound_Exchange（2024年项目且Beta已上线，属交易平台而非极早期打新。）, @bunkronstark（Starknet社交/市场应用且已见BUNKR代币与产品上线，非极早期打新。）, @harmonixfi（2023年老项目，收益优化产品已上线，非极早期打新。）, @Numpayapp（已发$NUM并完成回购销毁，支付产品已上线，非极早期打新。）, @swarmiumio（AI代理基础设施，非代币发射或打新，基础设施不收。）, @unseendotmoney（隐私基础设施且$UNSEEN已上线并有交易量/回购，非极早期。）, @HodlNFT1K（个人NFT KOL账号，非项目官方，仅转发抽奖。）, @postiz（社媒排程 SaaS 工具，推文全是流量与营收内容营销，非加密打新、发射台或早期代币项目）, @xlayer（无简介、0 推文、0 新粉，2014 年注册的老账号疑为抢注名称，与 OKX X Layer 无任何关联证据，也非极早期新项目）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3254)：ufNext=1664, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['Elysium']
