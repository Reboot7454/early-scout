# RESULT R2899

- 时间：2026-12-13 12:01 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 149（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 52）
- GetXAPI: balance_total 37.89 -> 37.734 | spendUsdEst≈0.1470
- smartFollow: {"calls": 18, "newHits": 1, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2616 -> 2666 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=62 nonNft=57 | keywordSentToDs=16 | nonKwSentToDs=10 (probed=61)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=6 | dsFallback=false
- docsSynced: true (candidates=442, bytes=2993959)

## 新收录 (0 张)

- 无新增收录

## 观察 / 拒绝

- watch (1): @DarkAgent4584（极早期 ERC-8004 Agent 工具（Swarm Phonebook），上链写评价即可参与，但尚无代币、铸造、白名单等发行预告）
- reject (25): @eCalmAlpha（该号是设 NFT 门槛的二手喊单社群，官号只发交易机器人返佣链接，无自建项目或打新动作）, @0xKATYA（Tempo 生态个人号，只发稳定币观点与团队动态，无官号铸造、白名单或可参与预告）, @RPTGx（个人链上研究号，围绕已上线二级标的 $OCTIO 做持仓追踪，非项目官号、无早期参与入口）, @unlostmoney（加密资金找回与托管服务，要求邮件验证后认领集中归集的资产，属高风险服务类，不是打新项目）, @Nico1_Fn（个人宏观与 AI 评论号，只发政策解读和长文，无项目官方身份与打新动作）, @flrande（定位为生活/ACG/宏观/AI 的个人号，仅评测模型与讨论宏观，无项目官方或铸造预告）, @NullableX（个人宏观交易评论号，聚焦美联储与巴塞尔新规解读，无项目官方身份或参与入口）, @Vincentqt03（FX 交易与政经文化个人号，发央行前瞻与长文，无项目官方发布或可参与动作）, @Gamearenahq（Celo 上的小游戏平台，v2 与 G$ 银行提现已上线运营，属已上线游戏而非极早期打新）, @BreathOfEstova（像素MMORPG游戏，公测已上线，属游戏类且已运营，不属极早期打新。）, @RogueInfra（Zcash矿池基础设施，已运营收费，非代币打新。）, @crypto_ninjas（加密新闻研究媒体，纯资讯解读，非项目打新。）, @DeVinci__Bot（打新跟单/喊单机器人工具，非项目方发币，属工具类。）, @newonpolsia（平台新品播报号，海量应用公告，非单一打新/meme项目。）, @flarememecoins（Flare meme币分析/追踪媒体号，非项目方发币。）, @AbsurdbunnyABSB（$ABSB已发币并有合约地址，非极早期；推文多为新闻聚合。）, @NoosProtocol（NOOS主网已运行并持续排放代币，非极早期可参与打新。）, @Payward（Kraken母公司，2013年成立的老牌金融机构，非打新。）, @qivaliseu（欧洲银行主导的欧元稳定币项目，已发EURqi，属合规基础设施。）, @Anchorage（2018年成立的老牌机构托管银行，属基础设施非极早期打新。）, @RWA_xyz（RWA数据平台已成熟运营，2022年老项目，非极早期打新。）, @Ente（个人号0推文无bio，非项目官号。）, @OndoPerps（Ondo旗下perp产品已上线可交易，非极早期未开盘项目。）, @nodemonkes（2023年首个Ordinals 10k老项目，非极早期打新。）, @Firelightfi（Flare上保险层产品已上线运作，非极早期未开盘项目。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R2900)：ufNext=2666, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['打新']
