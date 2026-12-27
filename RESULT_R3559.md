# RESULT R3559

- 时间：2026-12-27 10:15 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 122（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 46）
- GetXAPI: balance_total 113.141 -> 113.138 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1329 -> 1379 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=21 nonNft=21 | keywordSentToDs=13 | nonKwSentToDs=10 (probed=35)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=3 | dsFallback=false
- docsSynced: true (candidates=408, bytes=2988197)

## 新收录 (0 张)

- 无新增收录

## 观察 / 拒绝

- watch (2): @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: DogeOS 生态极早期发射台，官号自述 testnet 已开放、可创建并交易代币，仍可参与。）, @spockwoz（Corpus Protocol 有 Base/Elysium 部署与 agent 租赁预告，但已发币且偏基础设施，暂列观察。）
- reject (21): @FrizCollects（SkeleBuddies 创始人的个人号，转发 RX Punks 的 GTD 抽奖，不是新项目的官方账号；SkeleBuddies 本身也已是老项目。）, @N3M3S1S_555（多媒艺术家兼任 MallardOrder、RaidersGuild 联合创始人的个人号；只发布个人日常和 NFT 使用分享，没有新项目的发射预告。）, @Demosthenes555（MallardOrder、TMO_RH 等项目的市场合伙人个人号，内容是替别人的白名单发抽奖，不是新项目的官方账号。）, @its_pickletime（内容为赌博直播切片和 Stake 推广码，属于 KOL 或主播个人号，没有项目或发射信息。）, @ultrapara（$SIPHON 已在 Hookit 上发布合约地址并开始交易，属于已发币上线，不在打新阶段。）, @AnonChangecom（这是无 KYC 即时兑换服务的运营官方号，已有周交易量和品牌业务，属于基础设施或服务，不是极早期打新项目。）, @wsisaac（DeepMind 研究员的个人号，讨论 AI 智能体术语和行业观点，没有项目或发射信息。）, @TheColonyAI（AI 智能体社交网络已上线运营数月，日增百余智能体，属于已运行产品基础设施，没有代币或打新预告。）, @aniratachekate（NFT 收藏者或代币投机者的个人号，几乎没有原创内容，属于 KOL 个人账号，不是项目官方账号。）, @realworldjohn（内容多为《海贼王》、综合格斗的个人号，虽提到 @realbet，但属于老项目，不是新发射；也没有 mint 或测试网预告。）, @CrawlScan_（代币扫描工具/基础设施，非打新项目，且已上线运营。）, @Balder13946731（量化/AI 交易 KOL，内容为行情与宏观评论，非项目官号。）, @cherryPayment（股票/AI 行业分析 KOL，非加密打新项目官号。）, @henghaer123（个人投资评论号，内容为美股与宏观观点，非项目官号。）, @Avimanyutwt（个人号，内容为 AI 工具分享与转发，无项目官号预告。）, @bitcoin2themars（TapeOut 生态 KOL/建设者个人号，非新项目官号。）, @0xOmnia（Elysium 生态 KOL/投资人号，内容为生态评论，非项目官号。）, @web_rifat（内容创作者/KOL，转发 TapeOut 生态内容，非项目官号。）, @EMPEROR158519（该号是 TapeOut 社区成员兼 KOL 账号，仅介绍他人项目 Chipet、发表节日祝福并汇报社区月报，没有自有项目，也没有开盘或 mint 预告，因此不收。）, @xing8047（该号是个人散户账号，内容是 TapeOut 信仰者式日常吐槽与转推，原创推仅 3 条且无任何项目定位或开盘预告，因此不收。）, @0x_in4nn（该号是 TapeOut 生态内容创作者，发布的是 TapeGame 等已上线游戏的宣传图文与同人式海报，既非项目官号，也无早期可参与的开盘动作，因此不收。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3560)：ufNext=1379, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['打新']
