# RESULT R3249

- 时间：2026-12-20 20:01 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 55（SmartFollow 17、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 0、五核心栏 KW 1、Mentions 0 + 候选复核 26）
- GetXAPI: balance_total 125.405 -> 125.34 | spendUsdEst≈0.0530
- smartFollow: {"calls": 17, "newHits": 3, "errors": 1}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1414 -> 1464 (kept=50)
- laneReads: {"LayerZero": false, "Tape/电路": false, "GIWA": false, "DogeEVM": false, "BTC": false, "Starknet": false, "kwCore_打新": false, "kwCore_挖矿": false, "kwCore_台子/Meme": false, "kwCore_CAS20": false, "kwCore_GO盘": true, "kwCore_Elysium": false}
- keywordPromoted=4 nonNft=4 | keywordSentToDs=3 | nonKwSentToDs=10 (probed=20)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=3 | dsFallback=false
- docsSynced: true (candidates=407, bytes=2937299)

## 新收录 (0 张)

- 无新增收录

## 观察 / 拒绝

- watch (0): 无
- reject (13): @Ugbuericsam（个人号，做前沿市场写作或Substack通讯，与@gamegainsdotgg相关；无项目官网公告，也无任何代币、铸造或白名单预告。）, @yvngxruddy2_0（创始人个人号，推销社区与DAO托管工具Tessera（SaaS基础设施），没有发币、铸造或白名单等参与入口；此前已报道过多次，没有新进展。）, @Ushah999（NFT KOL或收藏者个人号，转发他人项目 GRUBZ 的 mint 细节，并转推自己的抽奖和生日内容；这不是项目官方号。）, @_kodziak（个人开发者号，做「touch grass」 lawn 小游戏站（换域名+上新两款小游戏），属于游戏或个人项目；没有代币发行或打新参与路径。）, @Onebozz_（CM或收藏者个人号，内容为求推荐mint、帮人抢白名单、晒自己在OpenSea扫货；不是项目官方账号。）, @inkatfun（$INKAT 代币已经部署并上线，运行在 hookit.fun，与 NVDA 配对；它不属于预发行打新，按「已发币上线」排除。）, @MSKxWeb3（内容创作者或社群主（AlphaZONE founder），推文以抽奖、合作推广为主，没有自有项目发行或铸造预告。）, @dannyengHQ（个人号，@affirm 产品经理，前创业者，谈 AI agent 与 fintech 观点；无加密项目、代币或铸造预告。）, @noetic_empath（创始人个人号，$MEKUSI 已经在 Solana 发币并上线，推文反复贴 CA，属于已发币项目创始人号，不是新打新。）, @MEKU_SI（项目官方号，但 $MEKUSI 已经在 Solana 上线；当前推文只是 AI 研究进展更新（STARGATE、TRINITY 等），不是代币发行或打新节点。）, @ohalo（@ohalo 是农业生物科技公司，主营杏仁和草莓育种，已与大型苗圃、大学合作量产，没有代币、mint 或预售活动，所以不属于打新标的；官号仅有 6 条推文，内容都是科研新闻。）, @nairaprop（@nairaprop 是尼日利亚的 CFD（差价合约）与合成品自营交易 prop firm，只是售卖挑战账户并举办促销活动，没有代币、公募或空投入口，因此不是加密打新标的。）, @speeddialtv（@speeddialtv 是科技新闻播客节目，由 De'Longhi 赞助，每周更新 YouTube 和 Spotify 视频，评论 AI 与就业等话题，没有代币、mint 或发行预告，属于媒体号，不予收录。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3250)：ufNext=1464, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['打新']
