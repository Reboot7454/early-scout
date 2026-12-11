# RESULT R2824

- 时间：2026-12-11 22:32 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 137（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 11.419 -> 11.276 | spendUsdEst≈0.1350
- smartFollow: {"calls": 18, "newHits": 2, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1983 -> 2033 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=57 nonNft=52 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=42)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=431, bytes=3181573)

## 新收录 (0 张)

- 无新增收录

## 观察 / 拒绝

- watch (1): @Fatcatpluss（极早期新号但零推文、无官网与项目信息，暂列观察待官宣）
- reject (33): @forkcast_eth（以太坊协议升级追踪/资讯号，非打新项目官号，无发币预告）, @Kikispams（个人 KOL 号，仅转发他人 @perpsonx GTD 名额，非自有项目官号）, @AustineChu26295（alpha 喊单个人号，转推多个 NFT 白名单，非项目自身官号）, @Frogtoshi_（Bitcoin Frogs 创作者个人号，老牌 Ordinals 项目已上线，非新盘预告）, @JpegRaider（NFT 合作对接/中介号，喊 GTD 名额，非项目自身官号）, @foryoustd（NFT 艺术家个人号，转发 @ama_protocol Wolf Gang 免费 mint，非项目官号）, @krevotrader（Ordinals/BTC 交易员个人号，无项目发售预告）, @BlindxxSquirrel（BAYC 藏家个人号，行情喊单，非打新项目官号）, @0xmryan（SpoutFi 创始人个人号，产品已上线，非极早期打新）, @ORACLEBULLx（Solana 上 Florida Man meme 币已部署上线并公布 CA，已过极早期参与阶段。）, @LayerZero_Labs（LayerZero 官方成熟基础设施号，无新 mint，非打新机会。）, @pandorfsol（个人开发者刷 GIWA 等测试网活动，非项目官方且无打新机会。）, @BreathOfEstova（像素 MMORPG 且公开 Alpha 已上线，属游戏非打新项目。）, @longwoodlabs（成熟链游工作室，无原创预告仅转推，无早期打新信号。）, @crypto_ninjas（加密新闻媒体号，纯科普解读 CAS20 等，非项目方打新。）, @DuneFennec（空账号，无推文无简介无任何项目信息。）, @QMSNetwork（Layer-1 抗量子区块链，基础设施且 Testnet 已运行，非早期打新。）, @realfi_co（稳定币 DeFi 产品已上线 swap/stake 并跨链部署，非极早期打新。）, @caleb_banister（LayerZero 联创个人号，非项目官方且推文为日常闲聊，无打新。）, @chillwithr2（加密访谈或直播节目账号，不是可参与打新的极早期项目官号）, @arilitan（个人账号（前LayerZero COO、Swish创始人），不是项目官方发号，也没有早期可参与动作）, @Dogepay_DRC20（Doge链DRC-20代币与交易市场早已上线运营，属于老项目，并非极早期仍可参与的项目）, @amiasmg（QED投资人个人号，只发表观点与转推，不属于项目官号或早期打新）, @QEDInvestors（全球风投机构账号，不是可参与的极早期打新项目）, @Bakxys（LayerZero高管个人号，ATLAS已上线，并非极早期可参与资产）, @blakecduncan（Alchemy工程师个人号，讨论后量子签名等技术话题，并非项目官号或打新）, @LoopScale（订单簿借贷协议已上线运行并有代币，属于老项目或基础设施，不在极早期）, @HalseyHuth（Moonpay或PayBox开发者个人号，不是项目官方发号，也无极早期可参与动作）, @PayBox（AI agent钱包、卡和x402产品已多端上线，属于成熟基础设施，并非极早期打新项目）, @ZeroKnownHQ（代币安全验证基础设施类账号，$ZKN v2 为项目自有代币，无公开 mint/参与入口，属基础设施不收。）, @flarememecoins（Flare 上 meme 币数据核查/分析自媒体账号，非打新项目，无代币发行或参与入口。）, @newonpolsia（Polsia 平台新用户应用公告聚合号，机械播报用户产品，非打新标的，无代币或 mint。）, @omniriskio（AI 加密风险情报分析工具账号，非打新/发射台项目，无代币发行或参与入口。）
- 404/失效 (1): @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R2825)：ufNext=2033, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['打新']
