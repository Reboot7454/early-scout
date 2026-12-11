# RESULT R2826

- 时间：2026-12-11 23:32 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 154（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 10.985 -> 10.824 | spendUsdEst≈0.1520
- smartFollow: {"calls": 18, "newHits": 1, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2083 -> 2133 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=55 nonNft=49 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=59)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=430, bytes=3171575)

## 新收录 (0 张)

- 无新增收录

## 观察 / 拒绝

- watch (4): @Frogtoshi_（这是已有 Bitcoin Frogs 创作者的账号，最新推文只是无文案视频，现在没有新的发射信息或参与入口。）, @JpegRaider（账号创建仅 10 天，会发“GTD spots/apply”，但没有点名项目主体，也没有官网。）, @pandorfsol（个人开发者号刷 GIWA/Push 测试网任务，非项目官号，无自身 mint 预告，仅列观察。）, @ZeroKnownHQ（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 极早期官号(46粉/2026-11创建)，官宣自家工厂首发 $ZKN v2，仍可参与）
- reject (30): @Kikispams（这是个人生活号兼 KOL 号，只转发他人 @perpsonx 的 GTD 信息，不是项目官方账号。）, @AustineChu26295（这是个人号，主要转述 Hamieverse、MossAI、CanvasBots 等他人项目，不是项目官号。）, @Fatcatpluss（0 条推文，无简介、无官网，没有任何可核实线索。）, @foryoustd（这是 NFT 艺术家个人号，替 @ama_protocol 的 Wolf Gang 拉票，不是项目官方账号。）, @0xmryan（这是 SpoutFi 团队的个人号，产品已上线 beta，不是打新项目。）, @FaradayYouTube（这是 YouTube 增长顾问、MCN 创始人账号，与加密打新无关。）, @berboche（这是个人号，讨论 launchpad 竞争和买卖操作，没有自有项目或发射信息。）, @citruscanine（账号介绍只写 stablecoins，内容是在给 Tempo 稳定币业务做科普，不是打新官号；个人号，项目体量也很大。）, @launches（空壳占位号，0 推文 0 关注无官网无项目定位，无任何官号预告。）, @BreathOfEstova（已公测上线的像素 MMORPG，属游戏且已发币上线阶段，不在收录范围。）, @crypto_ninjas（纯新闻媒体号，仅科普解读 CAS20 等标准与行业新闻，按规定不收。）, @LayerZero_Labs（LayerZero 官方公司号，ZRO 早已发币上线，内容为回购公告，非极早期打新。）, @DuneFennec（1 关注 0 推文的空白新号，无任何项目信息可评估。）, @QMSNetwork（抗量子 L1 公链基础设施，Testnet 2 已运行，属基础设施类不收，且无代币发行窗口。）, @caleb_banister（LayerZero 联创个人号，长期潜水无项目预告，个人号不收。）, @arilitan（前 LayerZero COO 个人号，几乎全为转推且无项目预告，不属于收录对象。）, @amiasmg（QED 投资人个人号，内容是金融科技观点与转推，非项目方且无打新动作。）, @QEDInvestors（老牌 fintech 风投机构号，只发行业评论，非打新项目）, @Bakxys（LayerZero CBO 个人号，非项目官方推特）, @blakecduncan（Alchemy 建设者个人号，讨论合规与后量子话题）, @LoopScale（Solana 借贷协议已长期上线运营，属老项目）, @HalseyHuth（MoonPay/PayBox 建设者个人号，非项目官方）, @PayBox（AI Agent 钱包产品已多端上线，属成长期基础设施）, @flarememecoins（第三方 Flare 数据科普分析号，非项目官号）, @newonpolsia（平台产品播报机器人号，罗列各类小工具，非打新项目）, @ryanzarick（LayerZero 联合创始人 CTO 个人号，非项目官号）, @OndoPerps（这是 Ondo 旗下以 RWA 永续合约为交易标的的交易所，已经上线运行并完成过交易竞赛，并非极早期、仍可参与的新项目。）, @OrdDropz（这是 BTC Ordinals 的发射台和市场，已上线并有成交，官号近期没有新铸造预告，不属于极早期、仍可参与的新项目。）, @QbitDotOrg（量子安全链的主网已于今年 7 月上线，钱包和核心版本也已发布，属于已经发币上线的老项目，不在极早期打新范围内。）, @Firelightfi（这是 Flare 生态的保险和收益层，stXRP 金库已产生真实收益，产品已经上线运行，并非早期打新项目。）
- 404/失效 (1): @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R2827)：ufNext=2133, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['台子/Meme']
