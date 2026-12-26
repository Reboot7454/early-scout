# RESULT R3539

- 时间：2026-12-27 00:16 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 151（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 113.626 -> 113.62 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 7, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 329 -> 379 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=26 nonNft=24 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=51)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=421, bytes=3002248)

## 新收录 (2 张)

- squbitink｜Squbit Ink｜@Squbitink｜打新｜focus:false｜links.x=https://x.com/Squbitink｜12-26 新建、仅 1 推的极早期官号，自述 Ink 链免费 mint（自付 gas），并预告谜题即将开放，符合收录标准。
- corpus-protocol｜Corpus｜@corpus_protocol｜Elysium 生态｜focus:false｜links.x=https://x.com/corpus_protocol｜Elysium 上 DeFi 原生 agent 协议，Season 1 即将开启、仍可参与，属极早期官号。

## 观察 / 拒绝

- watch (4): @fliqgg（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 官号 11-30 新建、仅 15 推的极早期 NFT 发射台，白名单已开放，官号预告登陆 Robinhood，且仍可申请参与，予以收录。）, @holdcomp（12-22 新建、仅 4 推的极早期 Ink 免费 mint 项目，但 12-26 23:12 已宣布 mint 打满，暂不可参与，待观察 $HODLCO 挖矿后续。）, @rybinfx（2019 年起的老牌 NFT 艺术项目（Crawlers），目前是 777 个蛋的领取/孵化活动，不是新开盘，暂列观察。）, @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 官号自宣 DogeOS 测试网全开放，可创建并交易代币，极早期仍可参与）
- reject (28): @coven_xx（个人交易者/KOL 号，内容是转发别人的免费 mint 信息，并非项目自己的官方账号。）, @stablemark_（Scam 研究员/Alpha 猎人的个人 KOL 号，只盘点他人项目，自身不是项目官方账号。）, @LitterBookApp（$LITTER 代币已在 pump.fun 发币上线交易（提供 30x boost 与手续费返还），不属于极早期未上线标的。）, @IQIM_Caltech（Caltech 量子信息研究机构的学术账号，与加密打新完全无关。）, @JQInews（马里兰大学/NIST 联合量子研究所的科研新闻号，与加密打新无关。）, @ArthurConmy（Anthropic 研究者的个人账号，讨论大模型与对齐，不是加密项目官方号。）, @tenoninfra（稳定币支付结算基础设施，非打新/预售项目，已成熟运营）, @lakzonevn（第三方每日 Mint Drops 汇总日历号，非项目官号）, @DebotZHT（已上线产品 Debot 的中文官方运营号，非打新项目）, @FLOPPYexplains（个人科普解读号而非 FLOP 项目官号，且为 testnet 挖矿无代币）, @nabimining（已上线 iOS 的放置挖矿游戏，游戏类别明确不收）, @clanker_world（Base 知名代币发射平台，老项目已上线，非极早期）, @Rahim4369（个人社区宣传号，且 $BEM 与 TapeOut 已发币上线）, @J72MeDia（足球视频剪辑账号，与加密打新无关）, @zakk_okx（OKX/X Layer 负责人个人号，非项目官号且为老项目）, @misaENFP（OKX 品牌经理个人 KOL 号，非项目官方推特，非极早期。）, @basednouns（2022 年老项目 Based Nouns，已发 $CHIPS 代币，非极早期。）, @BasedMiningCo（已运行约 8 个月的家庭挖矿池，已有多次 mint 轮次，非极早期。）, @ChipWorksRWA（$CHIPS 代币已上线，RWA 平台已运行，非极早期。）, @andrealopezuria（个人号，内容为旧 Telegram 号挖矿与 meme 币推广，非项目官方推特。）, @bitcoin2themars（2022 年中文 KOL/个人号，非新项目官方推特。）, @Etchy_FND（已进入 $Etchy 治理通过后的分配/领取阶段，非极早期可参与的新项目。）, @MostQin（个人 KOL/社区推广号（余烬世界 Tape/电路），非项目官方推特。）, @Debot_Official（成熟产品 DeBot 官号，已上线多链交易，非极早期。）, @goyabean_eth（个人 KOL 号（自述“最差投资者/HODL者”），内容为转发 BasedNouns、ChipWorks、BasedMining 生态动态；它是个人号，不是项目官号，且 $CHIPS 已发币上线，按新门槛不收录。）, @spockwoz（他是 Corpus 创始人个人账号（约 900 条推文），内容为开发日志；项目官方账号是 @corpus_protocol。个人号按门槛不收。）, @TapeAfeng（他是自述为 TapeOut 生态布道者的个人 KOL 账号，内容是中文长文转发和解读 X Layer、TapeOut 生态；它是个人号，不是项目官号，按门槛不收。）, @0xOmnia（他是 Kinetiq 关联个人账号（约 2.9 万关注者），评论 Elysium 测试网预编译与 LiquidV；是个人号，不是 Elysium 官方账号，按门槛不收。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3540)：ufNext=379, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['打新']
