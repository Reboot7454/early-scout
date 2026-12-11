# RESULT R2840

- 时间：2026-12-12 06:31 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 147（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 5、五核心栏 KW 5、Mentions 4 + 候选复核 54）
- GetXAPI: balance_total 8.263 -> 8.108 | spendUsdEst≈0.1450
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2783 -> 2833 (kept=50)
- laneReads: {"LayerZero": false, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": false, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=51 nonNft=46 | keywordSentToDs=19 | nonKwSentToDs=8 (probed=66)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=7 | dsFallback=false
- docsSynced: true (candidates=425, bytes=3098337)

## 新收录 (1 张)

- sashaonhigher｜Sasha (Sasha Bitcoin)｜@SashaOnHigher｜台子/Meme｜focus:false｜links.x=https://x.com/SashaOnHigher｜极早期官号（仅有6条推文、2个关注者）有独立官网sashabitcoin.com，并发布预热视频与图片，按极早期纯视频/图片预热官号予以收录。

## 观察 / 拒绝

- watch (0): 无
- reject (26): @kaleb0147（此账号是Space主持人和NFT KOL的个人号，只发布Perle Labs的解读长贴，并非项目官号，也没有任何可参与的早期打新入口。）, @Hector001X（内容为GM、meme图片以及与@Hamieverse的互动，属于个人NFT玩家号，并非任何项目的官方账号，也没有明确的mint或空投可供参与。）, @SarahSenobari（此账号是Black Forest Labs（AI公司）成员的个人号，讨论招聘、视频模型与公司动态，属于AI公司而非加密打新项目。）, @X0nderi（该号只有16个关注、发布时间在未来的新号，内容是对Solana代币（Orrery等）的开发者视角点评，属于分析型KOL号，并非项目官方账号。）, @BarmanPalak（这是个人号，在讨论AI token数据和@AskSurplus，并非项目官号，也没有任何可参与的早期打新动作。）, @0xcastle_chain（这是Solana/Rust审计师的个人职业号，发布安全审计的随笔与招聘类内容，并非项目方，也无打新发行。）, @AeoriDewa（这是个人的转推号，仅参与#ZoiHolidayRaffle抽奖并附上推荐码，并非项目官方账号，也没有可参与的发行。）, @TheMiningGuySA（这是南非实体矿业工程师的个人号，内容为矿业论坛、线下露营活动与电视节目，与加密打新无关。）, @arilitan（这是个人投资人号，仅在6月说“看好某团队即将上线”（未点名、无钟点、无官号），LayerZero任职背景不等于项目官方账号。）, @rwaperp（RWA永续合约交易平台已上线运营（减仓模式、交易赛），非极早期打新）, @tavu_app（匿名聊天App成熟产品，仅推NFT社区功能预告，非极早期加密打新）, @amiasmg（QED投资人个人号，无自身项目打新）, @firstholder_eth（免费NFT代铸服务号，靠捐赠gas，非可参与的新项目发行）, @QEDInvestors（QED创投机构官号，无项目打新）, @Bakxys（LayerZero CBO个人号，ATLAS已上线，非极早期打新）, @LayerZero_Labs（LayerZero官方，ZRO已发币上线，老项目）, @blakecduncan（Alchemy开发者个人号，无项目打新）, @LoopScale（Solana借贷协议已上线运营（含被盗恢复），非极早期打新）, @HalseyHuth（Moonpay/Paybox开发者个人号，无自身打新）, @PayBox（已上线 iOS/Android/桌面多端钱包基础设施产品，非极早期打新项目）, @USDDecentralize（USDD成熟超额抵押稳定币，TVL数十亿美元，非早期）, @ryanzarick（LayerZero CTO个人账号，非项目官号）, @OndoPerps（Ondo旗下永续交易平台已上线运营，非极早期）, @SocketAi（CrypticPump已发币$ASK并上线运营，非早期）, @TrinaVerse（个人Builder/Space主持人账号，非项目官号）, @OrdDropz（Ordinals交易市场/发射台已上线并有成交，非未开盘早期）
- 404/失效 (8): @Kaleb, @BreathOfEstova, @playcambria, @RogueInfra, @crypto_ninjas, @caleb_banister, @QMSNetwork, @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R2841)：ufNext=2833, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['挖矿']
