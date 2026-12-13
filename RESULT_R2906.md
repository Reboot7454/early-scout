# RESULT R2906

- 时间：2026-12-13 15:32 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 142（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 37.303 -> 37.155 | spendUsdEst≈0.1400
- smartFollow: {"calls": 18, "newHits": 2, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2966 -> 3016 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=93 nonNft=82 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=46)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: flash(thinking=True) empty/unparsed (finish=stop) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=405, bytes=2915434)

## 新收录 (2 张)

- runestailxyz｜Runestail｜@runestailxyz｜打新｜focus:false｜links.x=https://x.com/runestailxyz｜极早期官号发布Runes永续杠杆产品并已上线，仍处早期可参与
- pprgbthereal｜PPRGB｜@PPRGBthereal｜打新｜focus:false｜links.x=https://x.com/PPRGBthereal｜RGB 生态极早期社交资产，官号自建 P2P 交易平台仍在 Signet 测试，可参与

## 观察 / 拒绝

- watch (5): @e4_xyz（官号仅4条无实质项目信息，无预告内容，列观察）, @GldstnOnChain（Robinhood Chain 上投资机构类项目，已发币并有金库产品，非极早期打新）, @rooqtrade（Robinhood Chain 隐私永续 DEX，已发币 $ROOQ 并上线测试，非极早期）, @lumeotechnology（Robinhood Chain 品牌生成工具，已发币 $LUMEO，非打新）, @idlexnetwork（Robinhood Chain GPU 算力网络，已发币，偏基础设施非打新）
- reject (27): @allTheYud（AI对齐研究者个人号，非加密打新项目）, @JetJadeja（个人号推广tiny.xyz交易产品，非极早期打新官号）, @byrohanphilip（个人号分享AI研究，非加密打新项目）, @DavidPlakon（个人号日常分享，非加密打新项目）, @holdspacemoon（已发币上线并运营多日，非极早期可参与项目）, @Gamearenahq（游戏项目已上线运营，非打新且游戏不收）, @zhaidf_（个人交易心得分享号，非项目官号）, @pearlbridgexyz（跨链桥已上线运营，基础设施类不收）, @DiscoveryAlert（澳洲矿业小盘股资讯订阅服务，官号反复预告的是股票提醒产品，非加密打新资产）, @longbowlend（Robinhood Chain 上已上线的借贷协议，多市场与金库持续发货，属基础设施且非极早期）, @LayerZero_Labs（LayerZero 官方主体，ZRO 早已发行上线，属成熟老项目）, @BreathOfEstova（像素 MMORPG 游戏已公开 Alpha 长期运营，游戏类不在收录范围）, @perps（Solana 永续合约赛道资讯聚合号，非项目方官号，无可参与发行）, @crypto_ninjas（加密新闻媒体号，仅科普解读 CAS20 等标准，按规则媒体号不收）, @BitMask_App（RGB/闪电网络比特币钱包，2020 年起的成熟产品，GOAT 铸造已结束，非极早期）, @tesoro_wtf（$TORO v2 已发币上线并上 GeckoTerminal 图表，属已发币项目，非仍待参与的极早期）, @0xHedgehood（代币化股票期权协议，Web 与 iOS 测试版均已上线运行，属成熟产品非极早期）, @caleb_banister（LayerZero Labs 联创个人号，个人账号按规则不收）, @arilitan（个人号，前 LayerZero 高管，无项目发行）, @RGB_Bitcoin（RGB 协议官方科普/资讯号，非具体打新项目）, @amiasmg（QED 投资人个人号，无项目发行）, @QEDInvestors（风投机构号，非加密打新项目）, @Payward（Kraken 母公司机构号，非极早期打新）, @Bakxys（LayerZero 首席商务官个人号，非项目官号，无打新开放机会）, @blakecduncan（Alchemy 工程师个人号，基础设施从业者，非项目官号无可参与打新）, @AbsurdbunnyABSB（已发币上线老项目，官号实为新闻搬运并夹带代币宣传，非极早期）, @pantheonvaults（项目已上线约6个月，金库与代币已运行，非极早期）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R2907)：ufNext=3016, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['台子/Meme']
