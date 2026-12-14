# RESULT R2944

- 时间：2026-12-14 10:31 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 159（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 66）
- GetXAPI: balance_total 30.649 -> 30.477 | spendUsdEst≈0.1570
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1749 -> 1799 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=37 nonNft=33 | keywordSentToDs=23 | nonKwSentToDs=10 (probed=65)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=3 | dsFallback=false
- docsSynced: true (candidates=389, bytes=2850682)

## 新收录 (1 张)

- posterachain｜Posterachain｜@posterachain｜打新｜focus:false｜links.x=https://x.com/posterachain｜极早期L1官号，发布项目介绍与社区招募，仍处研究阶段可参与

## 观察 / 拒绝

- watch (1): @Elysticxyz（命中基础设施/Marketplace 规则兜底转 watch | DS原判: Elysium上自适应永续基础设施官号，已发CA并发布预告视频，极早期可参与）
- reject (31): @Lewis_burgess（个人交易者KOL，无项目官方预告，非打新标的）, @pasheur（个人KOL评论号，无自有项目或打新预告）, @Sikes_（Public COO个人号，股票行情讨论，非加密打新）, @0xend（gondixyz联创个人号，无项目打新预告）, @MYTO_fantasy（Base上梦幻足球游戏，已上线运营，非打新且游戏类不收）, @qryptbtc（抗量子钱包工具，已在Solana发币上线，非极早期打新）, @perpchute（Solana黑客松项目，shadow模式未上主网，无代币或打新预告）, @pearlbridgexyz（Pearl L1与以太坊桥，已上线运营，非极早期打新）, @perptools（成熟永续DEX官号，产品已上线，非极早期且无新发行窗口。）, @OrdiLinkTrade（Ordinals交易台已上线并发币，有回购销毁，非极早期新盘。）, @Himpool_（匿名矿池基础设施号，非极早期打新项目且无发行窗口。）, @crypto_ninjas（新闻研究媒体，纯CAS20等资讯解读，按规则不收。）, @LayerZero_Labs（LayerZero官方号但项目已成熟，非极早期可参与新盘。）, @caleb_banister（LayerZero联创个人号，非项目官号且无新发行。）, @arilitan（LayerZero前高管个人号，非项目官号且无新盘。）, @amiasmg（QED投资人个人号，非项目官号且无新发行。）, @QEDInvestors（VC机构号，非打新项目官号且无参与窗口。）, @Bakxys（LayerZero高管个人号，ATLAS已上线，非极早期新盘。）, @blakecduncan（Alchemy 工程师个人账号，讨论技术和行业，并非项目官号，也没有打新入口。）, @LoopScale（订单簿借贷协议已经上线并正常运营，还经历过攻击和恢复，显然不是极早期打新。）, @HalseyHuth（PayBox、Moonpay 员工个人账号，并非项目官号。）, @PayBox（AI 钱包、卡产品已经在 iOS、Android、Web 上线，不是极早期打新。）, @newonpolsia（这是平台自动播报新用户的账号，不是一个极早期项目的官号。）, @omniriskio（AI 加密风险分析基础设施已经持续运营，没有打新或发币的早期入口。）, @EkuboProtocol（Starknet 上成熟运行的 AMM 基础设施，已经上线多时，不是极早期打新。）, @ryanzarick（LayerZero Labs 的 CTO 是个人账号，不是项目官号。）, @OrdDropz（已经上线的 Ordinals 交易市场，有订单和版税机制，不是极早期打新。）, @SteakhouseFi（机构级稳定币金融工具，已经成熟，不是极早期打新。）, @reservoir_xyz（产品已上线数月且无新代币/预售，不符合极早期可参与门槛。）, @pecunfinance（$PEN 已发币上线并有 CA/迁移公告，属于已上线项目而非未开盘极早期打新。）, @FantasyWhales（AI 行情播报 bot，非项目官号且无早期发行线索。）
- 404/失效 (2): @marygooneratne, @vi
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R2945)：ufNext=1799, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['打新']
