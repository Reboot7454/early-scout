# RESULT R3028

- 时间：2026-12-16 04:59 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 140（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 5、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 11.8 -> 11.645 | spendUsdEst≈0.1380
- smartFollow: {"calls": 18, "newHits": 1, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2832 -> 2882 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": false, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=56 nonNft=49 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=47)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=401, bytes=2848450)

## 新收录 (0 张)

- 无新增收录

## 观察 / 拒绝

- watch (0): 无
- reject (34): @lauradang0（个人号，内容为 Corgi 市场招聘与生活日常，无项目代币或发行信息，按个人号不收。）, @lazersays（个人号（tplus_cx 机构增长），推文以美食、城市生活为主，非项目官号，不收。）, @ibmcrypt_sol（KOL 剪辑号，21 条中仅 1 条原创且为 GameFi 项目推广，非项目官号，不收。）, @_b33ts（个人号（Coinbase／Designing DeFi 设计师），推文多为生活照片，无项目发行信息，不收。）, @CyberRektruck（韩语个人 KOL，内容为 four.meme 项目分析与一级市场点评，非项目官号，不收。）, @CryptoNataNata（个人号（Kraken 员工），推文为 AI 生成小游戏 demo，非项目官号且无发行，不收。）, @0xTangle（个人号（Trueo BD／HL 生态），推文为 Hyperliquid 喊单与日常，非项目官号，不收。）, @dumbnamenumbers（以太坊 L2（0xFacet）联创／EIP-8182 作者个人号，属基础设施与研究，非打新，不收。）, @0xZerah（个人付费群 meme 交易 KOL（1 sol/月），内容为已上线代币喊单，非项目官号，不收。）, @TreasureHeroes（代币已于 12-15 14:00 UTC 上线且游戏已开服，游戏类项目已发币，按规则不收。）, @LayerZero_Labs（LayerZero 官方机构号，非极早期打新项目，且已发币上线。）, @realfi_co（RealFi 已上线稳定币 USDrf 与质押产品，属已发币老项目，非极早期。）, @crypto_ninjas（加密新闻研究媒体号，非项目官号，按规则媒体/KOL 号不收。）, @hollows_nft（Hollows NFT 已于 8 月完成 mint 阶段，属已上线老项目。）, @InsulaWorld（Insula World 已发币 $INSULA 并在 Robinhood 链上线运行，属已发币项目。）, @caleb_banister（LayerZero 联合创始人个人号，非项目官号，按规则个人号不收。）, @OranguNation（Orangu 为已上线 NFT 系列（OpenSea 有售），属老项目，非极早期。）, @arilitan（Ari Litan 为前 LayerZero COO 个人号，非项目官号，按规则个人号不收。）, @ereborbank（Erebor 为已获牌照运营的美国银行，非加密打新项目。）, @keepitKrocco（Krocco 为已上线 meme 角色号，无 mint/预售预告，非极早期可参与项目。）, @QuantumCats（已上线老项目，NFT 已铸造并在 Wizard Portal 交易，非极早期可参与打新。）, @hamieverse（TCG 游戏 IP 项目，已上线运营，属游戏类不收。）, @amiasmg（QED 投资人个人号，非项目官号。）, @Bitcoin_Punks_（已上线老 Ordinals NFT 集合，非极早期。）, @QEDInvestors（VC 机构号，非打新项目。）, @bitcoinshroom（已上线老 Ordinals 项目，非极早期。）, @Bakxys（LayerZero Labs 高管个人号，非项目官号。）, @blakecduncan（Alchemy 工程师个人号，非项目官号。）, @LoopScale（已上线借贷协议，非极早期打新。）, @HalseyHuth（Moonpay/Paybox 个人号，非项目官号。）, @TomatooKingdom（2022 年创立的多系列 NFT/Ordinals 项目，CaTomatoo Punks 等项目已完成 Mint Out 并在 Unisat、OpenSea、Ordbase 二级市场售卖；LINE 贴纸和 Kindle 书也都已上线，因此没有新的 mint、预售或极早期参与窗口。）, @PayBox（这是 MoonPay 团队开发的 AI Agent 钱包产品，已上架 iOS、Android、桌面端和 Web 端，属于已上线基础设施，没有代币发行、mint 或预售安排。）, @flarememecoins（该账号是 Flare 生态内第三方数据播报号，只实时统计 Uphold 的 FXRP Earn 金库与 FLR 行情，自身没有代币、mint 或任何可参与的发射活动。）, @omniriskio（这是 AI 风控情报内容号，推文停留在 6 月，已长期沉寂；内容都是行情哲学式文字，没有代币、mint、预售，也没有可用参与入口。）
- 404/失效 (1): @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3029)：ufNext=2882, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['Elysium']
