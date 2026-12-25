# RESULT R3486

- 时间：2026-12-25 21:46 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 144（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 114.536 -> 114.534 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 2, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 796 -> 846 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=46 nonNft=46 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=44)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=418, bytes=2987447)

## 新收录 (0 张)

- 无新增收录

## 观察 / 拒绝

- watch (2): @GiggleLearning（0 推文、无 bio、无官网，仅出现在 Discord alpha-1 观察频道，非官号自身预告，暂列观察。）, @redactpad（自我定位「private token launchpad」的极早期发射台，但官号 0 条推文、无官网，也没有任何开盘或参与信息，先观察。）
- reject (32): @52Hz_eth（个人 meme 分析 KOL 号，不是项目官方推特，只点评他人代币，无自身打新或预售入口。）, @noy_cos（个人号反复喊单 pump.fun 上的 MERS 同名代币，非项目官方推特，且代币已上线。）, @SolguruNFT（NFT 分析师兼项目 CM 的个人号，内容为闲聊与吐槽，非项目官方推特。）, @ayoolag60（NFT 抽奖/撸毛 KOL 个人号，非项目官方推特，所提 BARK_RH、Grimveil 均为第三方项目。）, @rira20233（Soneium 大使/个人创作者号，推文为 AlphaX 等推广与手作日常，非项目官方推特。）, @YumiC001（个人生活照片账号，17 条推文无项目定位、无官网，不符合极早期官号预告条件。）, @jonasciplickas（Scale VP 投资人个人号，内容为投资与生活杂谈，非项目官方推特。）, @jcspinell（CollabFund GP 个人号，仅评论和转赞，非项目官方推特。）, @RyanMWexler（SignalFire 投资人个人号，内容为 AI/VC 观点，非项目官方推特。）, @amiasmg（QED 合伙人个人号，内容为 fintech 投资观点，非项目官号且无打新预告。）, @deadpouule（Hookit 已上线运营的发射台创始人个人号，非极早期新项目官号。）, @MynerBtcMine（代币已在 Solana/Raydium 上线并公开销售，属已发币项目，非极早期可参与打新。）, @QEDInvestors（老牌 fintech VC 机构号，内容为行业报告与投资观点，非打新项目。）, @Zibitechfun（Solana 后量子安全基础设施 SDK 项目，属基础设施类，按规则不收。）, @clanker_world（Clanker 已成熟运营的发射台官号，非极早期新项目。）, @Bakxys（LayerZero CBO 个人号，内容为 ATLAS 已上线公告，非极早期新项目。）, @donordotcharity（$DONOR 已在 flap 上线并完成多轮交易与回购，属已发币项目，非极早期。）, @Hannah_juzi（中文 KOL 个人号，内容为行情与新闻评论，非项目官号。）, @LayerZero_Labs（LayerZero Labs 官方机构号，仅发布 ZRO 增持公告，非极早期新项目。）, @franggun12（个人号，主要做 GIWA、Starknet 测试网签到和积分任务，只转发他人免费 mint，不属于项目官号。）, @blakecduncan（Alchemy 开发者的个人号，谈智能账户与以太坊升级，不是打新项目官号。）, @world_of_stark（Starknet 链上卡牌游戏 testnet 开放试玩，属游戏类；没有代币首发或 mint 窗口，按规则不收。）, @LoopScale（Loopscale 是已上线的 Solana 借贷协议，有大量真实产品数据，属于成熟老项目。）, @HalseyHuth（个人号，在 Moonpay 和 PayBox 开发 AI；谈 x402 与代理工具，不是新代币首发官号。）, @PayBox（PayBox 是已上架 iOS、Android 和 Web 的 AI 代理钱包产品，属基础设施且非极早期首发。）, @kleffew94（Kevin 个人号，是 x402 联合作者，讨论 AI 评测和代理界面，不是项目官号。）, @caleb_banister（LayerZero Labs 联合创始人个人号，推文多为梗图，不是新项目首发官号。）, @arilitan（Ari Litan 是前 LayerZero COO 的个人号，最新原创为几个月前的投资感慨，无任何打新预告。）, @AnubisLayer1（主网已上线且达2.8亿笔交易的老公链，无新mint/预售，不符合极早期新收录门槛。）, @omniriskio（AI风控/行情分析内容号，无代币、mint、测试网或空投线索，属基础设施类不收。）, @J72MeDia（足球集锦剪辑媒体号，与加密打新完全无关。）, @ryanzarick（LayerZero CTO个人号，非项目官号，且Zero/ATLAS已上线，不属极早期可参与项目。）
- 404/失效 (2): @marygooneratne, @handle
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3487)：ufNext=846, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['台子/Meme']
