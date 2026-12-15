# RESULT R3025

- 时间：2026-12-16 03:28 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 155（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 5、五核心栏 KW 6、Mentions 4 + 候选复核 58）
- GetXAPI: balance_total 12.316 -> 12.147 | spendUsdEst≈0.1530
- smartFollow: {"calls": 18, "newHits": 5, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2682 -> 2732 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": false, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=63 nonNft=56 | keywordSentToDs=22 | nonKwSentToDs=7 (probed=66)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=9 | dsFallback=false
- docsSynced: true (candidates=400, bytes=2846534)

## 新收录 (2 张)

- satminer｜SatMiner｜@SatMiner｜打新｜focus:false｜links.x=https://x.com/SatMiner｜官号今日新建、仅 5 推，Solana 主网协议刚刚上线且 mint/存款仍可参与，属极早期可参与新盘
- etchyrunebiz｜Etchy Rune Biz｜@etchyrunebiz｜打新｜focus:false｜links.x=https://x.com/etchyrunebiz｜官号 12-15 新建、6 推、有官网，4,444 件 Solana mint 已开且自动铭刻比特币，仍可参与

## 观察 / 拒绝

- watch (2): @CryptoWax_NxS（官号实为比特币新闻播报并销售成品编号NFT商品，没有新mint或开盘事件，也不是未开盘的发射项目，先列入观察。）, @GIWA_by_Upbit（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 这是Upbit官方L2，官号多次明确主网尚未上线、只运行测试网（Sepolia OP Stack / Karst硬分叉），属于极早期且仍可通过测试网参与；即使没有开盘时间点，也按新门槛收录。）
- reject (25): @victorxva（个人设计师账号，2,377 推日常闲聊，无项目、无预告）, @attilablenesi（个人账号（2011 年创建、3,857 推），仅日常互动，无项目预告）, @brechio（个人号转发/提及第三方 @FomiesNFT，官号不是它，无自有项目预告）, @hedoescrypto（KOL 晒单/喊单号，带交易所邀请码，非项目官号无打新）, @ZUBENzetss（Web3 分析师/推广号，内容为第三方项目解读（perptools/Handles），非官方号）, @ManniASF（KOL 做 Velvet 推广线程，官方号是 @VelvetComputer 而非本号）, @realfi_co（已上线运行的老项目（sUSDrf 市值 $3.2M、APY 10.5%），非早期打新）, @crypto_ninjas（加密新闻媒体号（7.6 万推），纯新闻科普解读，不收）, @hollows_nft（2023年老NFT项目，8月已完成多阶段mint，官号9月起停更，非极早期不可参与。）, @flarememecoins（Flare链上数据核查/分析号，只播报他项目数据，自身无代币、mint或预售。）, @OranguNation（2022年艺术NFT项目，OpenSea版本已发行，近期仅发AI音乐视频与派送，无新mint。）, @ereborbank（美国全国性持牌银行，仅发存款与信贷企业新闻，非加密打新项目。）, @keepitKrocco（鳄鱼meme人设日常图文号，无代币、mint或任何发行预告。）, @uormapp（2026年5月上线的手机挖矿App，已运行数月并有勋章/大使计划，仅游戏与减半预告，非极早期打新。）, @QuantumCats（Taproot Wizards旗下Bitcoin NFT，已发售并在二级市场交易，官号无新发行。）, @hamieverse（TCG卡牌游戏IP，已在Comic-Con上线并办赛事，属已上线游戏，按规则不收。）, @Bitcoin_Punks_（2023年Bitcoin Ordinals首批10k PFP合集，早已铭刻完毕，无新发行。）, @bitcoinshroom（2024年老Ordinals艺术合集，仅零星发铭文作品与观点，无新mint。）, @TomatooKingdom（2022年老NFT项目，多链合集多已Mint Out，目前只推广二级市场和周边商品，没有新开盘或可参与的早期机会。）, @PQabelian（$ABEL已上线并可在MEXC、SuperEx和自有钱包交易，属成熟项目，非早期可参与打新。）, @baltexio（隐私跨链swap产品已上线运营，并接入第三方平台，属成熟基础设施，没有早期mint或预售价。）, @perptools（DEXTools官方的永续合约DEX早已上线，并接入LayerZero Atlas，属成熟平台，不是早期可参与的打新项目。）, @MaHaDi71Dm（该账号是个人免费mint信息与赏金内容转发号，不是项目官方账号。）, @pact_fi（$POW早已发币流通，平台长期运行staking池，2021年的账号属于成熟项目，不是早期打新项目。）, @upshift_fi（Upshift是稳定币金库基础设施，已与Uphold等机构上线多只产品，属于成熟基础设施和已运营项目。）
- 404/失效 (1): @1
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3026)：ufNext=2732, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['挖矿']
