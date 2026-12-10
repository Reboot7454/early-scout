# RESULT R2772

- 时间：2026-12-10 20:07 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 148（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 5、Mentions 4 + 候选复核 60）
- GetXAPI: balance_total 19.366 -> 19.205 | spendUsdEst≈0.1460
- smartFollow: {"calls": 18, "newHits": 4, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2500 -> 2550 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=42 nonNft=35 | keywordSentToDs=23 | nonKwSentToDs=7 (probed=58)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 | dsFallback=false
- docsSynced: true (candidates=460, bytes=3561706)

## 新收录 (1 张)

- rh-runners｜Robinhood Runners｜@RH_Runners｜台子/Meme｜focus:false｜links.x=https://x.com/RH_Runners｜官号宣布Robinhood Chain免费mint 888个，极早期可参与

## 观察 / 拒绝

- watch (0): 无
- reject (29): @NTE1928（个人交易博主，非项目官号，无打新预告）, @oppydoteth（个人开发者号，无项目发行预告）, @EnclausPrivate（AI安全工具/基础设施，非打新项目）, @bakefun_xyz（已发币上线并启动回购销毁，非极早期）, @TapprCash（已发币上线Solana，非极早期）, @fossilabs（老项目个人DApp，无新发行预告）, @LayerZero_Labs（LayerZero官方已发币成熟项目，非打新）, @caleb_banister（LayerZero联创个人号，非项目发行）, @arilitan（前LayerZero高管个人号，无项目发行）, @amiasmg（个人风投投资人（QED合伙人），讨论金融与AI，非打新项目官号。）, @QEDInvestors（老牌全球风投机构，发布行业报告，非加密打新项目。）, @Bakxys（LayerZero Labs CBO个人号，推广既有产品ATLAS，非新打新项目。）, @blakecduncan（Alchemy工程师个人号，讨论加密政策与密码学，非打新项目。）, @LoopScale（订单簿信贷市场协议，2021年创建已成熟运营，非极早期。）, @HalseyHuth（Moonpay/PayBox开发者个人号，推广既有产品，非新项目官号。）, @PayBox（AI钱包产品已多端上线成熟运营，非极早期打新项目。）, @Quantixfinance（机构级链上信贷协议，已发币并做空投，非极早期。）, @Evolution_DAO（私人VC基金号，仅含糊一句soon，无具体项目/预售发行，属投资机构非打新项目。）, @oddiyana_vc（早期区块链风投机构，宣传投资组合，非早期打新项目官号。）, @PinetSwap（$PINE 已发币并有合约地址与质押上线，非极早期，不符收录门槛。）, @ryanzarick（LayerZero 联合创始人个人账号，非项目官号且非打新。）, @OrdDropz（Ordinals 市场已运营、推特过万且为平台型，非极早期打新。）, @AveaiGlobal（Ave.ai 链上行情交易平台已成熟运营、推特四千余条，非极早期。）, @SteakhouseFi（机构级稳定币金库项目已成熟，推特两千余条，非极早期打新。）, @reservoir_xyz（收益金库产品已上线数月、TVL 成熟，非极早期。）, @X1_EcoChain（Layer-1 公链基础设施（节点/测试网），属基础设施类别不与收录。）, @spinor_（疑似 Montra/生态个人交易账号，非项目官方号且无打新动作。）, @Midas_Lab（挖矿 App 已上线并进入减半，属游戏/挖矿应用且非极早期。）, @perptools（DEXTools 旗下成熟永续 DEX，非极早期；自称 LayerZero 未核验。）
- 404/失效 (1): @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R2773)：ufNext=2550, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['GO盘']
