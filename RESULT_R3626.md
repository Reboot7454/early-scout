# RESULT R3626

- 时间：2026-12-28 19:47 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 147（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 111.593 -> 111.587 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 1, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1562 -> 1612 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=61 nonNft=60 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=47)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=445, bytes=3046257)

## 新收录 (3 张)

- sterlingaixyz｜Sterling｜@sterlingaixyz｜台子/Meme｜focus:false｜links.x=https://x.com/sterlingaixyz｜X Layer 上 RWA 收益层项目，官号已预告将推出“无反抢跑、无 dev”的 RWA meme 发行台，且仍是极早期、积分活动仍可参与
- pinksonink｜pINK｜@pinksonink｜打新｜focus:false｜links.x=https://x.com/pinksonink｜Ink 链上 1111 个免费 NFT 的官方账号，直接发布 WL 表单，目前仍可参与（官号已说 WL open，不要求具体时间点）
- snowxlayer｜SnowLayer｜@SnowXLayer｜台子/Meme｜focus:false｜links.x=https://x.com/SnowXLayer｜X Layer上新极早期发射台，仅3条推文、1关注，官号自述税分配机制与检查工具

## 观察 / 拒绝

- watch (4): @Glen_Ignix（这是创始人个人号，入口指向项目官号 @Ignixbot；它只称新品“about to ship”（即将上线），须待项目官号正式预告后再收录）, @autarksxyz（极早期官号（tw=0、fwing=3）有独立官网与清晰定位，但尚无任何推文或预告可确认）, @GiwaCat_（该账号是 GIWA Sepolia 测试网的猫咪 NFT 官方重建号，但 5,555 枚已全部 mint 完，当前没有新的白名单或公开参与窗口，先放入观察）, @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 该账号是 DogeOS 生态的模块化代币发射基础设施官方号，测试网已全面开放，可以创建并交易代币，处于极早期且仍可参与）
- reject (27): @0xLamps（该账号为个人号，只泛谈 AI、创业与生活，没有项目预告，也没有打新或发行线索）, @Onchainhuntz（这是 NFT 抽奖、GTD 分发的 KOL 号，属于第三方代发而非项目自身官号，自身没有可参与的发行）, @perpimons（已公开合约地址并上线交易（Solana pump），产品已正式上线，不属于极早期可参与的新发行）, @nicholasjgannon（这是个人号，账号主人有 DeepMind 背景，发布内容为 AI 研究观点，没有项目或打新发行）, @0xRajeev（这是以太坊安全研究者兼个人 KOL，内容以观点和转发为主，没有项目发行线索）, @tD_0101（这是链上数据分析师个人号，讨论别人的代币项目，没有自有项目或可参与发行）, @UnobservedHQ（该账号是汇总隐私币链上数据和新闻的统计自媒体，没有自有项目、代币发行或 mint，不属于打新雷达范围）, @Oringold_（该账号是中文 Meme KOL，只做 CAS20 叙事解读和情绪点评，自述不构成投资建议；它不是项目官方发布，也不存在仍可参与的早期发行）, @amiasmg（该账号是 QED 投资人的个人号，内容为 fintech 投资观点，推文停留在旧年份；它不是项目官方账号，也没有任何早期可参与事件）, @ethnimbus（该账号是 Nimbus 以太坊共识客户端的官方团队，属于基础设施项目；它只发布版本更新和会议内容，基础设施账号不收录）, @QEDInvestors（该账号是 fintech 风投机构的官号，发布行业报告和被投企业内容，不是任何可参与项目的早期发行账号）, @TapeOut_X（该账号只发布泛化的中文“生态共建”营销内容和圣诞问候，没有产品、官网和开盘信息，奖励也已发放完毕，因此不构成早期可参与事件）, @Bakxys（该账号是 LayerZero Labs 高管 Simon Baksys 的个人号；ATLAS 已正式上线，属于团队个人号，不建新卡）, @miningchamp（该账号是 PoW 矿池与币种数据对比工具站；该站于 2017 年建立，属于基础设施工具，既没有自身代币，也没有可参与的早期发行或挖矿准入）, @LayerZero_Labs（已发币上线的基础设施官方号，仅2条推文谈ZRO增持，非极早期新项目）, @blakecduncan（个人号，Alchemy工程师，内容为技术讨论，无早期项目发布）, @LoopScale（已上线成熟的Solana借贷协议，产品与代币已运行，非早期）, @HalseyHuth（个人号，PayBox/MoonPay成员，内容为行业评论与推荐，无早期项目）, @PayBox（已成熟运营的AI钱包产品，4.5万关注、1369条推文，非极早期）, @kleffew94（个人号，x402协议合著者，内容为AI/协议讨论，无早期打新）, @caleb_banister（个人号，LayerZero联合创始人，无早期新项目发布）, @arilitan（个人号，前LayerZero COO，无早期项目信息）, @extendedapp（Perp DEX已上线且XTEN代币已分发、空投申领中，非极早期）, @omniriskio（AI风控/行情分析资讯号，非打新项目，无mint或预售，非极早期。）, @okoxcoin（自称OKX吉祥物meme币，官方CA已部署上线，非未开盘打新，且有借势冒充合规风险。）, @cbspears（blockspace媒体人个人号，内容为播客/行业讨论与比特币符文日历工具，非打新项目。）, @Keji_Giwa（尼日利亚水上乐园Giwa Gardens经营者个人号，与GIWA链无关，属关键词撞名。）
- 404/失效 (2): @mountkoya_, @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3627)：ufNext=1612, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['台子/Meme']
