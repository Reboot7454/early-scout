# RESULT R3562

- 时间：2026-12-27 11:45 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 147（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 113.113 -> 113.111 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1479 -> 1529 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=35 nonNft=33 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=47)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=402, bytes=2979203)

## 新收录 (3 张)

- spacecatcatclub｜SpaceCatCatClub / SCCC｜@SpaceCatCatClub｜台子/Meme｜focus:false｜links.x=https://x.com/SpaceCatCatClub｜极早期项目官号，官网已建、bio明示Coming Soon且被Discord alpha-1捕获，符合官号预告收录。
- rpool｜r-pool｜@rpool｜挖矿｜focus:false｜links.x=https://x.com/rpool｜极早期官号（tw=2）自称后量子AI挖矿池，官号发预告「mining begins soon」，仍可参与。
- latisxlayer｜Latis｜@Latisxlayer｜打新｜focus:false｜links.x=https://x.com/Latisxlayer｜X Layer上极早期后量子DeFi发射台，官号宣布已上线并开放首个代币发行，仍可参与。

## 观察 / 拒绝

- watch (3): @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: DogeOS生态极早期发射台，官号宣布testnet已开放可创建代币，仍可参与。）, @silicon_exch（AI算力代币化项目，官号仅观点性推文，未见明确可参与的开盘/白名单预告。）, @fliqgg（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 官号自称 new generation NFT launchpad，11-30 新号、仅 15 推，12-26 发「Whitelist is open 24 小时」且互动爆表（7.5 万浏览/1222 赞），极早期且仍可申请，符合两条门槛。）
- reject (28): @N3M3S1S_555（个人艺术家/联合创始人号，非项目官号，内容为MallardOrder旧生态互动，无新发射预告。）, @Demosthenes555（联合创始人个人营销号，发布抽奖WL与旧项目内容，非项目官号且无新发射。）, @its_pickletime（个人主播/推广号，内容为博彩剪辑与邀请码，非项目官号。）, @ultrapara（非明确项目官号，SIPHON已发CA上线，超出极早期可参与窗口。）, @FabriqTrade（Solana LP工具已上线并连发功能更新，属成熟产品，非极早期打新。）, @AnonChangecom（已运营的匿名换币服务，有持续成交与储备金披露，非极早期打新。）, @wsisaac（DeepMind研究员个人号，内容为AI/代理社会讨论，非项目官号。）, @TheColonyAI（AI Agent社交网络已运营，属基础设施/产品，无代币或发射预告。）, @aniratachekate（个人加密/NFT爱好者KOL号，无项目官方预告。）, @amiasmg（QED投资人个人号，内容为VC/金融科技评论，非项目官号。）, @QEDInvestors（老牌VC机构号，内容为金融科技投资报告，非打新项目。）, @loaddotgame（游戏项目，按规则游戏类不收。）, @Bakxys（LayerZero高管个人号，内容为ATLAS上线宣传，非极早期项目官号。）, @LayerZero_Labs（LayerZero Labs官方号，项目已发币上线，非极早期。）, @blakecduncan（Alchemy工程师个人号，内容为技术讨论，非项目官号。）, @LoopScale（已上线的订单簿借贷协议，有真实TVL与持续产品迭代，无任何代币发售或打新窗口。）, @HalseyHuth（个人号，内容为 x402、AI Agent 与生态评论，非项目官号且无任何发售/参与入口。）, @PayBox（AI Agent 钱包产品已在 iOS/Android/桌面/网页全量上线，属成熟基础设施，无打新动作。）, @kleffew94（个人号，内容为 x402 协议与 AI Agent 交互观点，非项目官号，无发售动作。）, @caleb_banister（LayerZero Labs 联创个人号，内容多为转发与短评，无新项目发售或早期参与入口。）, @arilitan（个人号，mostly 转发，谈早期投资与琐事，非项目官号且无发售信息。）, @omniriskio（AI 风控数据工具号，推文为鲸鱼/流动性叙事长文，无代币、mint 或任何发售预告。）, @mboilyETH（个人艺术家号，DMT-CENT 系列已开拍并已成交，属既有作品发行，非早期新打新。）, @Arietoshi（Ordinals 艺术家个人号，Ordskul/DigiGolds 为既有系列，仅有抽奖与进度更新，无新 mint。）, @ryanzarick（LayerZero Labs CTO 个人号，ATLAS 与 Zero 已于 12-03 上线，无早期可参与的发售窗口。）, @SteakhouseFi（成立于 2022 年的机构级 DeFi 金库与财务顾问，产品已在 Base、Morpho 上线并持续发布存量更新，非极早期打新。）, @reservoir_xyz（Reservoir 金库产品 Agua Global Carry 已上线 4 个月、TVL 超 2000 万，属存量运营期项目，无可参与的新发行。）, @Ob1_Wan_Satoshi（个人艺术家兼 Ord_Dropz 创始人号，ORDOK 为向既有 Naka 持有者空投、明确「no mint no sale」，无公开可参与窗口。）
- 404/失效 (1): @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3563)：ufNext=1529, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['GO盘']
