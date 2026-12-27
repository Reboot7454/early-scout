# RESULT R3560

- 时间：2026-12-27 10:45 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 144（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 62）
- GetXAPI: balance_total 113.129 -> 113.129 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1379 -> 1429 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=29 nonNft=29 | keywordSentToDs=21 | nonKwSentToDs=10 (probed=47)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=1 | dsFallback=false
- docsSynced: true (candidates=405, bytes=2983958)

## 新收录 (1 张)

- useencrypt｜Encrypt｜@UseEncrypt｜台子/Meme｜focus:false｜links.x=https://x.com/UseEncrypt｜极早期官号首发项目预告：基于 pumpfun 的抗量子（SLH-DSA）发币台，官号自称 Coming soon，符合官号预告收录条件。

## 观察 / 拒绝

- watch (2): @ultrapara（已发币SIPHON并在hookitfun上线交易，属已上线项目，非极早期。）, @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: DogeOS 生态极早期发币平台官号，官方宣布测试网全面开放、可创建并用 $DOGE 交易代币，仍可参与。）
- reject (28): @FrizCollects（老牌NFT项目创始人个人号，仅转发合作抽奖，非新项目官号。）, @N3M3S1S_555（MallardOrder联合创始人个人号，仅日常互动，无新项目预告。）, @Demosthenes555（MallardOrder联创个人号，内容为抽奖与观点，非新项目官号。）, @its_pickletime（博彩直播剪辑KOL个人号，非项目官号。）, @AnonChangecom（无KYC兑换服务已运营，非打新项目。）, @wsisaac（DeepMind科学家个人号，讨论AI话题，非项目官号。）, @TheColonyAI（AI agent社交网络已运营，非加密打新项目。）, @aniratachekate（NFT收藏者个人号，仅转发，无项目预告。）, @realworldjohn（realbet/游戏项目个人号，内容为动漫讨论，非打新。）, @amiasmg（QED 投资人的个人号，内容为创投与金融评论，并非项目官方账号。）, @CrawlScan_（这是已上线且已发币的持币扫描工具和基础设施，并非未开盘的极早期打新项目。）, @QEDInvestors（这是 QED 风投机构的公司官号，发布行业报告与观点，与打新无关。）, @Bakxys（该账号是 LayerZero Labs CBO 的个人账号，讨论公司产品 ATLAS，并非独立可参与的新打新项目。）, @LayerZero_Labs（这是 LayerZero Labs 的公司官号，项目成熟且已发行并上线 ZRO，不属于极早期可参与打新。）, @blakecduncan（这是 Alchemy 开发者 Blake Duncan 的个人账号，发布技术讨论，不属于项目官方账号。）, @LoopScale（这是已上线运营的 Solana 订单簿借贷协议官号，产品成熟且持续发新金库，不属于极早期打新。）, @HalseyHuth（这是 Moonpay 与 Paybox 相关人员的个人账号，内容讨论 AI 智能体，并非可参与的打新项目。）, @PayBox（AI Agent 钱包已上 iOS/Android/桌面/Web 并有独立官网与融资背书，属成熟基础设施产品，无 mint/白名单/等待名单等可参与入口。）, @kleffew94（x402 论文联合作者的个人 KOL 号，内容为观点、转发与个人研究，非项目官号且无任何可参与早期动作。）, @caleb_banister（LayerZero 联创个人号，仅有零散闲聊式推文，LayerZero 早已发币上线，无新盘或早期参与入口。）, @arilitan（LayerZero 前 COO 的个人生活号（简介自述保姆遛狗），无任何项目预告或可参与入口。）, @omniriskio（AI 风控情报工具号，内容全为行情叙事文案，无代币、mint、白名单或等待名单等任何可参与入口，且近期无更新。）, @ryanzarick（LayerZero 联创兼 CTO 个人号，讨论 Zero/ATLAS 等已上线主线项目，非极早期新盘，无 mint 或白名单入口。）, @SteakhouseFi（机构级 DeFi 金库与顾问机构，产品在金库与借贷协议上运行已久，属成熟实体且无早期参与入口。）, @reservoir_xyz（收益金库产品已上线数月且 TVL 超 2000 万，属成熟运营阶段，无极早期参与窗口。）, @boomer_btc（Barefoot Mining CEO 个人号，内容为比特币区块大小、后量子等行业评论，无任何可参与打新内容。）, @MeteoraEco（Meteora 生态官方号，母项目已发币且 launchpad 生态成熟，shipmas 仅为社区创作活动，非极早期新盘。）, @RaccooonForge（该账号是个人开发者号，推文只是在更新自研 TapeCircle/TapeGit 链上 Git 工具，未发币、未建卡，也没有 mint、白名单或预售预告；它属于个人号和基础设施，不予收录。）
- 404/失效 (1): @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3561)：ufNext=1429, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['挖矿']
