# RESULT R3674

- 时间：2026-12-29 21:17 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 138（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 109.9 -> 109.895 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 1, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 845 -> 895 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=55 nonNft=51 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=38)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=459, bytes=3069683)

## 新收录 (2 张)

- vigilumnetwork｜Vigilum Network｜@VigilumNetwork｜挖矿｜focus:false｜links.x=https://x.com/VigilumNetwork｜极早期PoW链官号，测试网已上线可参与挖矿
- 0xhullapp｜HULL｜@0xHULLapp｜打新｜focus:false｜links.x=https://x.com/0xHULLapp｜极早期官号，仅3推有官网与产品定位，发布预告视频

## 观察 / 拒绝

- watch (2): @rdotfun（官号自述为Pumpfun类发射台但0推文、0关注，无任何预告或可参与信息）, @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: DogeOS 上的极早期代币发射台官号，测试网已开放，仍可参与，符合收录。）
- reject (30): @roshrav（个人号，内容为SpaceXSI/个人动态，无项目官号打新预告）, @muallimin_biri_（仅一条土耳其语问候，无项目定位与预告）, @m0dest___（艺术家个人号，NFT绘画内容，非打新项目）, @Kihicate（无任何原创推文，仅转推，无项目信息）, @0xKruzz（KOL/创作者号，推广AI视频工具，非项目官号）, @Index_inds（房地产指数基础设施，已上线USHP产品，属传统金融基础设施非打新）, @OmegaXReview（个人评论号，无项目/代币信息）, @MOSS_Create（AI视频创作工具平台，非加密打新项目）, @darshanraju（个人号，X平台创作者相关讨论，无项目打新信息）, @UmbraPrivacy（已上线运营的隐私协议，非极早期打新项目）, @amiasmg（QED投资人个人号，非项目官号）, @OnChainGm（已上线多链工具平台，非极早期打新）, @iamselfagent（Kosmo Protocol已上线发射台，非极早期）, @QuantaXlayer（已发币上线（有CA），非极早期）, @QEDInvestors（风投机构官号，非打新项目）, @Treggs6（个人KOL号，非项目官号）, @Bakxys（LayerZero CBO个人号，非项目官号）, @GemtoolsX（$Gemtools 已于 12-29 在 Xeris 上线并公布 CA，属已发币上线，且为第三方工具类。）, @agamafinance（RWA 收益基础设施，账号 2026-04 建号且已运营较久，非极早期打新项目。）, @LayerZero_Labs（LayerZero 官方号，ZRO 已上线且项目成熟，不属极早期打新。）, @ForesealFi（$FSEAL 已于 12-28 在 Ink 上线并公布 CA，属已发币上线项目。）, @nexushield（Monad 上支付层基础设施，非打新或发射台，且账号已运营较久。）, @luciaprotocol（营销基础设施老账号（2022 年建号），已进封闭测试与空投 Season 1，TGE 在 2027 Q1，非极早期打新。）, @blakecduncan（个人账号（Alchemy 开发者），非项目官方推特。）, @LoopScale（链上信贷老项目，产品已上线运营多年，非极早期打新。）, @HalseyHuth（个人账号（MoonPay/PayBox 成员），非项目官方推特。）, @PayBox（2024年老牌AI Agent钱包产品，已上架iOS/安卓/桌面端，45K关注，属成熟上线产品，非极早期仍可参与的打新机会）, @kleffew94（个人号（x402作者、投资人），非项目官方推特，无任何极早期可参与打新信息）, @HODLonAnubis（$HODL已发币上线，官方自述ATH市值$20M，属已上线老meme，不再极早期）, @AstraCoreGlobal（2023年老钱包产品，只是给第三方Call Dog白名单导流，无自身极早期可参与打新）
- 404/失效 (1): @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3675)：ufNext=895, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['打新']
