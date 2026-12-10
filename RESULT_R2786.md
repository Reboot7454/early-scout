# RESULT R2786

- 时间：2026-12-11 03:07 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 143（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 2、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 5、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 17.166 -> 17.024 | spendUsdEst≈0.1410
- smartFollow: {"calls": 18, "newHits": 10, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 83 -> 133 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=49 nonNft=43 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=50)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=439, bytes=3461876)

## 新收录 (0 张)

- 无新增收录

## 观察 / 拒绝

- watch (1): @hapecorp（官号零推文，仅官网与 Discord 渠道，无任何官号预告可建卡）
- reject (33): @wyattlonergan（VanEck Ventures 投资人个人号，非项目官号且无任何打新预告）, @alexmatthews95（BH Digital 投资人个人号，仅观点与转推，无项目预告）, @llamaintern（个人号，讨论已上线 Yield Basis，非极早期新项目官号）, @ClaryxAperture（$CLARYX 已在 Solana 发币上线并交易，不属未发项目）, @studwud（个人号，The Crypt 为链上游戏项目，游戏类不收）, @Tomooze_（零原创推文，无项目名与官网，无法确认打新标的）, @longwoodlabs（2022 年老 GameFi 工作室账号，游戏类且近期无原创预告）, @YabThem（个人营销与广告位账号，非项目官号）, @syrupsid（Maple Finance CEO 个人号，老项目已上线无新打新信号）, @MaestroBots（老牌多链交易机器人，Maestro One 已上线运营，产品成熟，并非极早期打新）, @wearejpegfrens（JPEG Frens NFT 合集已在 OpenSea 上线，当前做的是 Grail 燃烧拍卖，并非新 mint）, @longbowlend（Robinhood Chain 借贷协议，多个市场与闪电贷已上线，产品成熟，并非打新）, @caleb_banister（LayerZero 联合创始人个人账号，并非项目官方账号）, @HollowedNFT（Hollowed NFT 已售罄，并进入 OpenSea 二级市场交易，并非早期 mint）, @GldstnOnChain（Goldstein 链上投资基金多个金库已上线，并有收入与代币质押数据，产品成熟，并非打新）, @arilitan（LayerZero 前 COO 个人账号，并非项目官方账号）, @Quotrons404（Quotrons ERC-404 合集已在 OpenSea 多笔成交，并进入二级交易，并非早期 mint）, @choplogsapp（Chop 波幅挖矿产品与 $CHOP 代币已上线，chNVDA 已 live，产品成熟，并非打新）, @ixsfinance（IXS 是 2021 年老项目，$IXS 代币与 RWA 产品已上线运营，并非打新）, @amiasmg（QED投资人个人号，无项目预告，非打新标的）, @UpochTech（Robinhood Chain上agent工具，已发币(CA)且非打新）, @QEDInvestors（传统VC机构号，无打新预告）, @HeyResearch（安全审计研究机构，已发币，非打新）, @Bakxys（LayerZero高管个人号，ATLAS已上线，非极早期打新）, @LayerZero_Labs（LayerZero官方号，已发币老项目，非打新）, @blakecduncan（Alchemy工程师个人号，无项目预告）, @LoopScale（Solana借贷协议，已上线运营，非极早期打新）, @HalseyHuth（PayBox/Moonpay团队成员个人号，无独立打新预告）, @PayBox（AI agent钱包产品，已上线运营，非极早期打新）, @ryanzarick（LayerZero CTO 个人号，Zero/ATLAS 已上线且 ZRO 早已发币，属老项目个人号不收。）, @CieloFinance（交易终端已 Live 上线且 39K 关注，成熟产品非极早期，无打新入口。）, @OrdDropz（Ordinals  marketplace 早已 Launch Today 运营中，1 万+推文属成熟项目，非早期。）, @zainbacchus（Cronos Labs/Ult 相关个人号，母链与代币早已存在，属老项目个人号不收。）
- 404/失效 (1): @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R2787)：ufNext=133, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['台子/Meme']
