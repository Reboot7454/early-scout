# RESULT R2872

- 时间：2026-12-12 22:32 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 155（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 62）
- GetXAPI: balance_total 42.615 -> 42.449 | spendUsdEst≈0.1530
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1266 -> 1316 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=79 nonNft=74 | keywordSentToDs=21 | nonKwSentToDs=10 (probed=63)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=1 | dsFallback=false
- docsSynced: true (candidates=435, bytes=3008671)

## 新收录 (0 张)

- 无新增收录

## 观察 / 拒绝

- watch (4): @galenlowkey（个人号讨论高杠杆 perp 构想，无官号确认的发行或参与入口）, @e4_xyz（极早期官号仅发情绪贴，无任何项目定位或预告）, @sagehhub（第三方社区 hub 转述他方免费 mint 合作，非项目自身官号，列观察不建卡。）, @lakzonevn（第三方 mint 日历聚合号，非任何项目官号，列观察不建卡。）
- reject (27): @morenatiyahh（个人模特账号，无任何加密项目或打新预告）, @yaowenjiaozi_（KOL/CM 个人号，仅转发他人项目与游戏体验，非项目官号）, @distractedm1nd（Zcash Labs 员工个人号，讨论PoW/量子，非打新项目）, @blakeminhokim（Myosin 联合创始人个人号，讨论GTM/AI，非打新）, @Aryonchain（VC研究员个人号，评论项目与市场，非项目官号）, @m_mark_0（Allium 产品个人号，几乎全转推，无项目发行）, @pooja_eth（Rain 产品负责人个人号，讨论稳定币卡，非打新）, @pat_mayr（Prelude 联合创始人个人号，讨论网络安全/保险，无发行预告）, @JustHunt__（独立开发者产品发布目录，非加密打新/发射台，无代币或 mint 可参与。）, @Icebergdotcash（已发币上线并持续回购分红的 prop firm，非极早期。）, @BreathOfEstova（已公测上线的像素 MMORPG 游戏，游戏类不收。）, @DeVinci__Bot（自动喊单机器人，非项目官号，无自有发行。）, @playcambria（$RSGP 已发币并在多平台交易的老项目。）, @Dogepay_DRC20（DRC-20 代币已发行流通的老项目，市场功能持续迭代。）, @rwaperp（已上线运行的 RWA 永续合约平台，近期进入 reduce-only，非极早期。）, @Payward（Kraken 母公司级成熟金融集团，非极早期打新项目。）, @LayerZero_Labs（LayerZero 官方主体，$ZRO 早已发币上线，属老项目，不存在极早期参与窗口。）, @caleb_banister（LayerZero 联创个人号，只聊技术与日常，无任何项目发射预告。）, @arilitan（前 LayerZero CPO 个人号，几乎全是转推，无官号级项目预告。）, @amiasmg（QED 合伙人个人号，聊 fintech 与 AI，无代币或铸造类参与入口。）, @qivaliseu（欧洲银行联盟的欧元稳定币项目，白皮书已发布且面向指定合作方，2027 才公开，非极早期打新。）, @QEDInvestors（老牌 fintech 风投机构官号，发布行业报告与播客，无任何项目发射。）, @Bakxys（LayerZero 商务负责人个人号，宣传 ATLAS 已上线，属成熟业务无早期参与口。）, @blakecduncan（Alchemy 工程师个人号，讨论抗量子签名与政策，无项目发射。）, @LoopScale（已上线并有真实资金的链上信贷协议，近期为风控暂停金库，属成熟项目。）, @HalseyHuth（MoonPay/PayBox 团队成员个人号，发 AI Agent 观察，无发行或铸造信息。）, @PayBox（产品已在iOS、Android、桌面端和Web端上线，官号以转推为主，没有mint、预售或公售的预告，因此缺少仍可参与的极早期机会。）
- 404/失效 (2): @TheVIPER0224, @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R2873)：ufNext=1316, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['GO盘']
