# RESULT R3136

- 时间：2026-12-18 11:29 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 144（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 134.692 -> 134.531 | spendUsdEst≈0.1420
- smartFollow: {"calls": 18, "newHits": 2, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1998 -> 2048 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=50 nonNft=48 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=49)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=427, bytes=2923373)

## 新收录 (1 张)

- pins-qbit｜PINS | P2MR Inscriptions｜@pins_qbit｜打新｜focus:false｜links.x=https://x.com/pins_qbit｜极早期官号（8 关注/3 推文，2026-11 新建）宣布 Qbit 链 P2MR 开放铭文已上主网且开源，仍处可参与阶段

## 观察 / 拒绝

- watch (4): @nftsupply（极早期但零推文、零关注、无官网无预告，无法确认项目与参与方式，先列观察）, @variance_xyz（自称 Gambling 2.0 区块链且有官网，但官号零推文无任何预告或参与入口，先列观察）, @boboboro_roboto（2026-12-14 新号、#alpha-1 捕获，但无 bio、无官网、时间线无可读内容，无法判定项目与参与方式）, @orisondev（有官网 orison.dev 与关联 @OrisonLabs，但零推文无预告/参与入口，先列观察）
- reject (29): @adamamcbride（个人号（EmblemVault CSO），推文为观点与推广，非极早期新项目官号）, @RiolaAdri58499（个人中文生活号，仅发红包视频，无任何项目信息）, @griffinjack（Blue Ace Ventures 投资人个人号，推文为 AI/消费观点，非极早期项目官号）, @VieiraWarg（个人交易员号，全部为转推、无原创、无项目）, @jareddk（Anthropic 联合创始人个人号，内容为 AI/生物学研究，非加密新项目）, @Tokenized99（个人推广号，推文全为他人手机挖矿App拉邀请码返佣，非项目官号也无自身可参与打新。）, @RamsesExchange（2022年老牌多链DEX，RAM/xRAM已发币并稳定运营，无任何极早期发行或参与机会。）, @perptools（DEXTools官方永续DEX，产品已于LayerZero ATLAS全量上线并进入Season 2积分，属已上线基础设施而非极早期打新。）, @crypto_ninjas（加密新闻研究媒体号，日更行业快讯，非项目方官号也不提供任何可参与机会。）, @LayerZero_Labs（LayerZero Labs官方财务号，ZRO早已上线发币，推文仅为二级市场增持说明，非极早期。）, @caleb_banister（LayerZero联合创始人个人号，内容为零散闲聊，非项目官号。）, @DogiDrc20（DOGI为2023年3月首发的DRC-20代币，已上线并有1.1万+持仓与DAO治理，属已发币老项目。）, @DEFADE_（已上线的代币风险扫描/信号SaaS工具（9链），仅做数据分析与跑出倍数的营销，无mint、白名单或空投预告。）, @arilitan（前LayerZero COO个人号，推文仅2条原创且为日常闲聊，非项目官号。）, @amiasmg（QED Investors合伙人个人号，内容为Fintech/VC观点，非项目官号。）, @QEDInvestors（老牌金融科技VC机构号，非加密打新项目，无代币发行或参与机会，属机构/媒体类不收。）, @Bakxys（LayerZero高管个人号，属个人号不收，非独立极早期打新项目。）, @blakecduncan（Alchemy工程师个人号，个人技术观点，非项目官方号，属个人号不收。）, @LoopScale（Solana链上借贷协议已上线长期运行，非极早期，无新代币发行可参与。）, @HalseyHuth（个人号，聚焦MoonPay/PayBox及Solana生态观察，非独立极早期打新项目。）, @PayBox（AI钱包产品已上线iOS/Android/Web多端，属成熟产品，无代币发行或预售，非极早期。）, @ApyPulsePro（链上APY/TVL数据分析工具号，属数据/媒体类，非打新项目，无发行可参与。）, @omniriskio（AI加密风险分析工具号，属数据/基础设施，无代币发行或极早期参与入口。）, @OrdDropz（Ordinals发射台/市场已运营约一年、推文过万，非极早期，且当前仅为转发他方拍卖，无新发行。）, @conduitxyz（区块链基础设施/RaaS公司，属基础设施不收，无代币发行或极早期参与机会。）, @envio_indexer（成熟开发者基础设施，自2023持续运营，推文均为索引器技术教程卡片，无任何新发行或参与机会，且属基础设施不收。）, @ryanzarick（LayerZero Labs 联合创始人兼 CTO 个人号，所述 ATLAS/Zero 已上线，属老项目进展分享，个人号不收。）, @Icebergdotcash（去中心化自营交易平台已上线运营、$ICE 已发币并持续回购派息，属已发币存量项目，不符合极早期仍可参与门槛。）, @SteakhouseFi（2022年成立的机构级稳定币收益管理方，Morpho/Kamino等金库已成熟运营，属老项目机构号，无早期发行或参与机会。）
- 404/失效 (1): @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3137)：ufNext=2048, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['台子/Meme']
