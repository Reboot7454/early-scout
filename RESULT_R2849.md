# RESULT R2849

- 时间：2026-12-12 11:01 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 148（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 2、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 42）
- GetXAPI: balance_total 6.573 -> 6.414 | spendUsdEst≈0.1460
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 116 -> 166 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=39 nonNft=36 | keywordSentToDs=14 | nonKwSentToDs=7 (probed=66)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=21 | dsFallback=false
- docsSynced: true (candidates=421, bytes=3056728)

## 新收录 (0 张)

- 无新增收录

## 观察 / 拒绝

- watch (3): @X0nderi（极低关注开发者号，持续写 OrreryNode 等 Solana AI 推理项目分析，但本人非项目官号，Orrery 已发币。）, @ApeMeta8（TapeOut/$BEM 生态 KOL，非项目官号，官方 @TapeOutWorld 未在列故列观察）, @MakkuOnChain（项目为 Space Goonz 免费 mint，但说话的是发射台创始人个人号，官方 @SpaceGoonzNFT 未在列）
- reject (38): @kaleb0147（个人 Space 主持号，内容是 Perle Labs 等他人项目的解读线程，不是项目官号，也没有自家可参与标的。）, @Hector001X（个人 NFT 玩家号，仅晒 Tosheez 白名单申请和喊单，没有自家项目官号发声。）, @BarmanPalak（个人发帖号，只是转述 AskSurplus 日 token 量与 base 地址，无自家项目或参与入口。）, @0xcastle_chain（Solana/Rust 审计师个人号，内容是安全审计与行业感悟，不是打新项目官号。）, @stagedhappen（Dot（@usedotai）已上线产品与 $DOT 质押，属已发币成熟项目，非极早期可参与。）, @bladethechamp（时间线 20 条全为转推、零条官号原创，无任何项目预告或自有标的。）, @Qsantabald（$QSANTA 已在 Starknet 发币并反复贴出 CA，属已上线 meme，按规则不建新卡。）, @crypto_ninjas（加密新闻媒体号，CAS20 属纯新闻科普解读，规则明确不收此类媒体号。）, @playcambria（Cambria 为 MMO 游戏且 $RSGP 已于 10-29 上线交易，属已发币游戏项目，按规则不收。）, @newonpolsia（该账号是 AI 小工具聚合发布号，用来逐条播报平台新用户，并非加密项目官号，也没有代币、打新或链上参与入口。）, @USDDecentralize（USDD 是老牌超额抵押稳定币，官网和收益产品早已上线运营，不属于极早期、仍可参与的阶段。）, @OndoPerps（Ondo 永续合约产品已正式上线，OpenAI 私募市场已可交易，还举办过交易竞赛，因此不属于极早期、仍可参与的项目。）, @RedPandaMining（这是矿业 YouTuber 的个人账号，只发布资讯和视频，并非项目官方账号，也没有可参与发行的入口。）, @Firelightfi（Firelight 的 DeFi 保险协议已上线运营，有约 5000 万美元的活跃承保额和 APR 数据，早已过了打新阶段。）, @ConnorSullie（这是 Firelight CSO 的个人账号，只做项目宣传与招聘，并非项目官方账号。）, @SpaceAlphaX11（该账号做美股太空板块个股分析，涉及 RKLB、SPCX、PL 等行情解读，与加密打新无关。）, @FortySaidIt（该账号是娱乐兼赌场推广 KOL，内容为短视频和 Rainbet 投放，并非项目官方账号。）, @ApeMeta8（该账号为 TapeOut 布道型 KOL 个人号，并非 TapeOut 官方账号，项目也已上线并发行，因此不符合收录标准。）, @xing8047（该账号为中文 tapegame 推广返佣个人号，推文含邀请链接、拉人和充值返利，并非项目官方账号。）, @kaleb0147（个人教育家号，仅为 Perle Labs 写分析长贴，非项目官号且无参与入口）, @Hector001X（个人 NFT 玩家号，只晒 Tosheez 白名单申请截图，非项目官号）, @X0nderi（低粉个人分析号，讨论的 Orrery 代币已在 Solana 流通，不属未开盘极早期）, @BarmanPalak（个人号转述 AskSurplus 数据，无项目官号属性与打新动作）, @0xcastle_chain（Solana/Rust 审计师个人号，只发安全行业观点，非项目方）, @stagedhappen（Dot/usedotai 产品已上线并有 $DOT 质押，属成熟运营项目非极早期）, @bladethechamp（零原创内容、纯转推，无任何项目或发行信息）, @Qsantabald（$QSANTA 已在 Starknet 发币并公开合约地址，属已上线 meme 非极早期）, @crypto_ninjas（加密新闻媒体号，纯资讯解读 CAS20 等，按规则媒体号不收）, @playcambria（$RSGP 已于 10 月上线并在 OpenSea 可交易，属已发币游戏项目）, @newonpolsia（账号为 Polsia 平台新用户 AI 产品公告，非加密发行项目）, @USDDecentralize（USDD 为成熟超额抵押稳定币，TVL 十亿美元级，非极早期项目）, @OndoPerps（Ondo 体系已上线永续产品，用户量与产品成熟，非极早期）, @RedPandaMining（个人矿工 YouTuber，内容为挖矿与行情吐槽，非项目方）, @Firelightfi（Firelight 已上线运营，活跃承保约 5000 万美元，属成熟 DeFi 协议）, @ConnorSullie（Firelight CSO 个人号，属项目高管个人发言，非官号）, @SpaceAlphaX11（美股航天股分析号，内容为 SPCX/RKLB 等行情解读，非加密打新）, @FortySaidIt（赌场赞助推广与猎奇视频号，无任何加密项目发行信息）, @xing8047（中文分销售卖号，以充值返利、拉人进群招经销商为主，属推广盘）
- 404/失效 (18): @Kaleb, @kingprodi, @0xSunRun, @AeoriDewa, @foryoustd, @Daviedood, @BreathOfEstova, @1, @MiningRabid, @GatysiumProject, @Dogepay_DRC20, @GOJIPOWER, @copedotcash, @brtfit, @rwaperp, @NoosProtocol, @ZeroKnownHQ, @flarememecoins
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R2850)：ufNext=166, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['打新']
