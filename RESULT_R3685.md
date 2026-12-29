# RESULT R3685

- 时间：2026-12-30 02:46 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 145（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 109.689 -> 109.687 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1395 -> 1445 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=33 nonNft=31 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=45)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=445, bytes=3055173)

## 新收录 (2 张)

- relayterminal｜RELAY｜@relayterminal｜台子/Meme｜focus:false｜links.x=https://x.com/relayterminal｜X Layer 上独立项目的官号，仅 2 条推文、21 名粉丝，AI 一键发币已开放且人人可参与，属极早期。
- memecrewfun｜MemeCrew｜@MemeCrewFun｜打新｜focus:false｜links.x=https://x.com/MemeCrewFun｜官号已发布 Solana 限量 NFT 合集 1 月 5 日开售的倒计时，仍可参与，而且账号处于极早期

## 观察 / 拒绝

- watch (4): @TheDeep_xyz（这是 Ink 链上单币流动性 DeFi，可通过积点参与；但官号最近推文停在 4/30，无新发售，暂列观察。）, @luciaprotocol（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 官号正在推广预 TGE 空投 Season 1 与闭测，当前仍可参与，属于发币前极早期项目）, @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 官号宣布 DogeOS 上模块化代币发射台测试网全面开放，仍可参与，且获 DogeOS 支持）, @AnubisLayer1（这是 EVM L1 新链，主网已上线；官号只发隐私、RWA、科普和生态欢迎内容，自身没有代币或白名单官宣，仅有第三方代币在其链上销售，因此列入观察。）
- reject (28): @krombet_ig（这是 iGaming 行业评论/KOL 号，并非项目自己的官方账号，也没有任何可参与的打新或预售入口。）, @ryanxaler（《网上南宁》属于游戏项目；官号明确表示不会发币，目前只进行天使轮融资，项目又属于游戏类，因此不符合收录条件。）, @0xCorvusCorax（这是个人 KOL/艺术家号，内容为 $INK/$BOOK 生态点评与站台，并非项目官方账号。）, @clonkapp（AI 智能体/多订阅编排工具，SaaS 已开放使用，非加密打新项目、无代币或预售。）, @BiaLos（这是个人 NFT 艺术家/KOL，所提合集 mint 已结束，非新项目官号也无可参与打新。）, @OnzoreAI（这是具身智能 R&D 账号，0 推文、无代币与任何参与路径，不属加密打新。）, @everygen（这是 AI 视频创作工具，非加密项目、无代币或预售，属工具类不收。）, @Cramer___（这是个人工程师账号（当前在 fal，曾在 Coinbase/Base），并非项目官号；所提游戏是个人开发项目，没有打新动作。）, @Treggs6（这是 Treggs 的个人 KOL 账号，仅点评 Launch to Seed 等项目，并非项目官号自己发布的预告）, @OnChainGm（这是已上线运营的水龙头、跨链和任务聚合工具站，并非极早期、仍可参与的新发行项目）, @SlateAgent（$SLATE 已通过 Montra Agent 在 Elysium 上线发币，而且这是 AI 办公工具，不属于尚未开盘的极早期项目）, @ZeroScanNet（Zero 链社区区块浏览器属于基础设施，而且并非 LayerZero 官方账号，因此不收录）, @bittensor（该账号全部为转推，没有官号原创预告，而且 Bittensor 已是老项目，因此不收录）, @spinor_（这是涉及 Montra 和 Cashcat 的个人 KOL 账号，内容为观点评论，并非项目官号自己发布的预告）, @mynt_josh（MCGlive 创始人的个人账号，只分享观点和仓位，并非项目官号自己发布的预告）, @dogdamassa（$DOG 社区/KOL 号，已发币老项目，无新打新或早期参与机会。）, @ianai_lab（$DOG 数据/内容 KOL，已发币老项目，无早期发射。）, @TangoTango（个人 $DOG 最大化者，纯转推，无官号预告或新发行。）, @Jova_Beta（$DOG 推广个人号，已发币老项目，无新打新。）, @BMCryptoSwe（Bitcoin/Runes 数据资讯 KOL，$DOG 老项目追踪，无新发射。）, @etherfuse（已上线 RWA/稳定债项目，非极早期，无新 mint/预售。）, @ALGO_BRO（Algorand 个人喊单 KOL，非项目官号，无新发射。）, @MCGlive（加密媒体/播客节目账号，非项目官号，无自身打新。）, @AstraCoreGlobal（已上线钱包基础设施，仅推广合作项目 whitelist，非自身早期打新。）, @cryptolution101（YouTube/数据分析 KOL，$DOG 与 Ledger 新闻内容，非项目官号。）, @RWAFoundation_（该账号是 RWA 行业数据/科普媒体号，无自身代币发行或可参与入口，且已运营多年、体量大。）, @kabuild131419（该账号是个人 KOL 号，只发 BTC 行情复盘和 TapeOut 生态观察日报，既非项目官方，也无 mint 或白名单。）, @EMPEROR158519（该账号是 TapeOut 社区 contenido 创作者，非项目官方号，仅发社区宣传视频与想法，无 mint。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3686)：ufNext=1445, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['挖矿']
