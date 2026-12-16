# RESULT R3062

- 时间：2026-12-16 22:29 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 152（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 148.589 -> 148.428 | spendUsdEst≈0.1500
- smartFollow: {"calls": 18, "newHits": 1, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": ["Nekohood (NEKO) (@Nekointhehood) · 12-16 22:20 CST"]}
- ufCursor: 1415 -> 1465 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=96 nonNft=78 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=56)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=413, bytes=2876789)

## 新收录 (4 张)

- rassiebrah｜The Stoned Rat JPEG Cult (rassie)｜@rassiebrah｜打新｜focus:false｜links.x=https://x.com/rassiebrah｜本人即项目方的比特币 Ordinals 铭文《The Stoned Rat JPEG Cult》官号，139 枚、420 sats/钱包限 1 枚，目前仍在 Ord-X 可 mint（称仅剩 35 枚）
- nekointhehood｜Nekohood (NEKO)｜@Nekointhehood｜打新｜focus:false｜links.x=https://x.com/Nekointhehood｜Robinhood Chain 上 NEKO NFT（1500 份）官号，GTD/OG 免费、公售 $0.50，12-16 22:21 CST 官宣公开 mint 已开，极早期且仍可参与
- sentravoid｜Sentra｜@sentravoid｜打新｜focus:false｜links.x=https://x.com/sentravoid｜官号 12-11 新建、仅 5 天，自己发预告「tomorrow. 2pm utc」并于 12-16 22:05 CST 官宣 $SNTR 上线 Pons、LP 100% 销毁，属官号一手极早期项目。
- agencpad｜AgenCPad｜@agencpad｜台子/Meme｜focus:false｜links.x=https://x.com/agencpad｜官号 12-08 新建、尚未被广泛发现，AgenC 智能体发射台与平台币 $AGENCPAD、首币 $AGGIE 均已上线并每分钟链上回购销毁，仍处极早期可参与阶段。

## 观察 / 拒绝

- watch (1): @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 官方号极早期（tw26/fol39/fwing15），DogeOS Chikyū测试网上可编程发射台，官号连发预告视频并已开社区，仍处早期可参与。）
- reject (29): @SpoiledBySpoily（个人交易/吐槽号，发 $ANT 行情与市场评论，无自有项目或预告）, @yfazar22（印尼个人短视频创作者，发 Facebook 视频与 ChatGPT 试用，非加密项目）, @smolemaru（既有 NFT 项目 @ZaibatsuWagies 的艺术家个人号，仅有「想在 ink 做点新东西」空泛说法，无新项目官宣或 mint）, @aakj_g（个人 NFT 收藏/抽奖号，只转发他人 mint 清单与 whitlist 抽奖，非项目官号）, @TheEzperiment（尼日利亚拉各斯线下电子音乐派对（EZPERIMENT 02.01.27），与加密打新无关）, @jonnabutija（韩国个人育儿/交易日常号，零星提到 0G 节点与 AI 免费额度，非项目官号）, @ross_dallbricht（维也纳个人号，运营既有 CryptoWiener NFT 与恶搞电视台，无新项目或预售）, @marco_derossi（Levanto Labs CEO 个人号，Sage 决策模型已于 7 月上线，属既有产品讨论而非极早期打新）, @SpiderPool_com（老牌矿池（2014年起、约8%全网算力），仅企业并购与会议动态，与极早期打新无关。）, @UnityLabs_Tech（开发外包/SaaS公司，主业沙龙管理软件，YinDAO代币称2027年Q1才发，非极早期可参与。）, @crypto_ninjas（加密新闻媒体号，纯资讯报道，无自有项目或首次发行。）, @MetaDAOProject（2023年成立的成熟Solana募资平台，当前Folio等raise是第三方项目且已开盘交易，非账号本身极早期。）, @OctoPeepsNFTs（2022年成立的成熟NFT/IP项目，近期为工具推广与持有人奖励，无新mint或早期发行。）, @MynerBtcMining（代币已上线Raydium，且为重复刷屏的挖矿分币模板文案，风险极高、非极早期。）, @LightBullData（$BLIQ已于12-16 22:26官宣上线BNB Chain，属已发币项目，不符合极早期条件。）, @NftNoss（自9月起无实质更新，仅零散短句，无可参与的新发行或公告。）, @InterLinkDropsX（以推广他人挖矿项目凑内容的分销/推荐号，主推Sible挖矿推荐链接，非自有极早期项目官号。）, @Dog_Planet_ERC（2021 年老项目，Base 上 DPC/DPS 矿币与 Meta NFT 长期运营，DOGEVerse 属既有铸造，不是极早期新盘。）, @ZombabieZ_nft（2022 年老 NFT 项目，mint 早已结束，近期只推周边商店与免费网页小游戏，不在极早期。）, @Companeons（2024 年项目，Phase 2 预售内容停在 9 月底且已多月无更新，供 5,555 中已铸约 2,000，非极早期。）, @solskypilots（2024 年 Solana NFT 项目，官号日更 GM/GN 互动刷量，谜盒与铸造价体系均为存量，非新收录。）, @repponet（2024 年项目且已发币上线（Base 上 $REPPO），Eval API 已有约 $381K ARR 并持续回购销毁，属成熟项目非打新。）, @OnchainBridges（2022 年老项目，RWA/NFT 跨链合规基础设施，近期推文基本是主办 Twitter Spaces，无新发行与可参与机会。）, @UniFy_io（2023 年 D-commerce 建站平台，官号 21 条仅 2 条原创，最后原创在 8 月，无新发行或仍可参与的早期动作。）, @GoatzNFT_（2022 年多链 NFT 项目已满四周年，近期内容为迁移与抽奖，属老项目无新发行。）, @perptools（DEXTools 官方永续 DEX 已正式上线并运行 Season 2 积分活动，属已上线成熟产品，非极早期可参与的新发射。）, @ShiniRealms（老项目（2023 年创建），当前推文只有他方 NFT 抽奖与合作活动，官网 mint 页非新发射，无仍可参与的极早期入口。）, @LayerZero_Labs（LayerZero 官方主体号，仅发布 ZRO 金库增持公告，无新项目发射或可参与额度，不属打新标的。）, @TheChillBugs（自身 NFT 合集已上线并完成多轮持有者奖励分发，本轮内容仅为他项目 Dust Bunnies 的 GTD 抽奖，非极早期新发射。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3063)：ufNext=1465, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['GO盘']
