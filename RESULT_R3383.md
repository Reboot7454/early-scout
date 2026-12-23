# RESULT R3383

- 时间：2026-12-23 15:07 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 144（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 116.125 -> 116.12 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 1, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1880 -> 1930 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=48 nonNft=47 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=46)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=361, bytes=2885283)

## 新收录 (1 张)

- leoonink｜LEO｜@LEOonINK｜台子/Meme｜focus:false｜links.x=https://x.com/LEOonINK｜该账号是 Ink 链上极早期狗狗 Meme 的官方账号，仅有 1 条原创推文就宣布“#LEO is live on @hookitfun”；项目处于极早期且刚开盘、仍可参与，因此按照极早期官方预告收录。

## 观察 / 拒绝

- watch (3): @Qavvixyz（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 该账号是 Solana 后量子基础设施项目的官方账号，处于极早期（tw=38、fwing=7）；它连续发布 Capsules RC8 在主网上线，并公开招募后量子开发者，因此仍可参与，符合新收录的两条门槛。）, @ShareholderRH（该账号是慈善和“Trump Accounts”主题的社区代币官方账号，捐赠合约可验证，但其代币已通过 Pons 的 creator fees 机制运行，且参与窗口与项目性质待确认，因此暂列入观察。）, @StarkQuanta（命中基础设施/Marketplace 规则兜底转 watch | DS原判: Starknet 官号自建无许可 NFT 发射台并已开 Genesis 付费 mint，极早期仍可参与。）
- reject (30): @Zerodartz（该账号是个人隐私技术研究者和博主账号，官方时间线没有原创推文，也没有项目官号属性或任何打新预告。）, @boot_GENESIS（该账号是 AI 文明模拟类内容账号，属于游戏内容；其代币 CA（…pump）已发币上线，按规则已发币上线与游戏不收。）, @Queen25921733（该账号是南非建筑与清洁用品公司的个人商业号，内容为建材报价推广，与加密打新完全无关。）, @0xRay518（该账号是个人交易类博客，内容多为多空喊单和纯链接帖，没有项目官方账号属性，也没有极早期项目预告。）, @MetaBaz7（该账号是个人 Web3 教育或交易领域的 KOL，内容为行情点评和对他人项目的评论，不是自身项目官号，也没有新的发行预告。）, @rootnepp（该账号是个人 NFT alpha 和抽奖搬运账号，只帮第三方项目转发白名单与 GTD 抽奖，不是项目官方账号，也没有自身发行。）, @leo1yu（该账号是个人内容创作者或播客主持账号，分享个人成长和创作日常，不是项目官方账号，也没有任何代币或铸造预告。）, @Auto_Router（AI 模型路由基础设施，非打新/发射台，且无任何代币或 mint 预告）, @Uni_Hexa（已上线运行的 BTC 原生资产 DEX，属成熟老项目，非极早期打新）, @ZKGraph（代币已上线（有 pump 合约地址与锁仓），属已发币项目，非极早期）, @Blockpaws88（无任何推文、无官网、无预告，仅像素 paw 简介，无实质项目线索）, @Tokenized99（Pi Network 手机挖矿 KOL/推广号，非项目官号，属挖矿类媒体号）, @heypcbai（AI PCB 硬件设计工具，属基础设施/工具类，非打新项目）, @Testnetly（测试网聚合/教程媒体号，非项目官号，属基础设施资讯类）, @Rates_Exchange_（利率互换 DeFi 协议已在 Base 公测上线，属成熟产品，非极早期打新）, @OndoPerps（Ondo 旗下永续合约产品，已上线交易，属成熟项目非极早期）, @ProprXYZ（Hyperliquid/Polymarket 自营交易平台，已运营有营收，属成熟项目非极早期）, @Peplord（PulseChain行情资讯KOL/媒体号，非项目官号，无任何新项目mint或发行预告。）, @CrusherHODL（PulseChain个人分析博主，仅喊话与转发，无项目官号身份或新盘线索。）, @QRLedger（2017年即已上线的抗量子老项目，主网与$QRL代币长期存在，非极早期。）, @bittensor（已成熟运行的AI公链主网项目，官号0原创仅转推，非极早期。）, @PQabelian（2022年主网已上线并发行$ABEL的抗量子隐私链，属老项目。）, @QANplatform（2019年成立的抗量子L1，已发币并进入主网审计阶段，非极早期。）, @cellframenet（2018年老项目，节点主网多版本迭代，代币早已流通，非极早期。）, @quranium_org（2024年成立并已上线/发币的量子安全L1，非极早期仍可参与项目。）, @dr_pegger（PulseChain宏观分析个人KOL，无项目官号属性与新盘预告。）, @VexicanHexican（HEX/PulseChain社区喊单号，非项目官方，无任何新发行线索。）, @DeFiTriggs（PulseChain 老币圈个人行情类账号，非项目官号，无打新活动。）, @yourfriendSOMMI（12.8 万推文的行情 KOL/YouTuber 个人号，非项目官号。）, @anza_xyz（Solana 核心客户端工程团队（基础设施），非新发行项目。）
- 404/失效 (1): @lev_sats
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3384)：ufNext=1930, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['Elysium']
