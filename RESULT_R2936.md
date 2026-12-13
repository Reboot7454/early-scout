# RESULT R2936

- 时间：2026-12-14 06:31 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 150（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 32.022 -> 31.862 | spendUsdEst≈0.1480
- smartFollow: {"calls": 18, "newHits": 1, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1349 -> 1399 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=37 nonNft=32 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=55)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=393, bytes=2853649)

## 新收录 (0 张)

- 无新增收录

## 观察 / 拒绝

- watch (1): @lasercatgg（Solana 极早期狙击/跟单工具，闭测开放但仍属工具类非打新）
- reject (33): @0xend（个人号（Gondi 联创），仅比特币/量子话题讨论，无自身项目打新预告）, @Temi_eo（摄影 KOL 个人号，只参与他人（perpsonx/TwinTown）mint，非项目官号）, @edeyow（个人号（ZyperLabs 联创），发自己的 mint 战绩评论，非项目官方预热）, @Lewis_burgess（交易员个人号，仅一条「Gm..Let's talk」，无项目、无打新预告）, @j_mart（前 Coinbase 个人号，AI/宏观讨论，无项目打新）, @asiangirlintech（个人号做线下社群活动（getoffline），非加密打新项目）, @tcoratger（以太坊基金会研究员个人号，技术讨论，非项目官号打新）, @mustafa01ali（Shopify 工程师/天使个人号，自建工具，无加密打新）, @HadickM（Dragonfly 合伙人 VC 账号，观点/安全讨论，非项目官号）, @alteperfect（NFT KOL 账号，内容为社群/段子，无自身项目打新预告）, @crypto_ninjas（加密新闻/研究媒体，非项目官号，纯科普报道不收）, @caleb_banister（LayerZero 联创个人号，非项目官方发行号）, @arilitan（LayerZero 前COO个人号，非项目发行账号）, @amiasmg（QED投资人个人号，属VC个人非项目官号）, @QEDInvestors（风投机构官号，非可参与打新项目）, @Bakxys（LayerZero CBO个人号，非项目官方发行号）, @LayerZero_Labs（LayerZero Labs 公司号，ZRO已发币属老项目，非极早期）, @blakecduncan（Alchemy工程师个人号，非项目发行官号）, @LoopScale（Solana借贷协议，已长期运营上线，属老项目非极早期）, @HalseyHuth（个人号（Moonpay/PayBox 员工日常与技术吐槽），非项目官号也未发任何 mint/参与预告。）, @PayBox（AI agent 钱包基础设施，产品已上 iOS/Android/桌面/网页，属已上线老项目，非极早期打新。）, @newonpolsia（聚合展示平台新用户产品的机器人式账号，非加密项目官号，也无任何代币发行或参与入口。）, @omniriskio（AI 链上风险分析工具，产品化运营中，无任何 mint/白名单/开盘预告。）, @ryanzarick（LayerZero CTO 个人号，讲 ATLAS/Zero 已上线进展，属个人号且项目已发币上线。）, @OrdDropz（Ordinals 交易市场/挂单平台已在运营，近期推文均为推广第三方铭文（SATDIALS、BTC LAND），非自身极早期发行。）, @EkuboProtocol（Starknet 上老牌 AMM，产品长期运行，非极早期项目也无新发行。）, @SteakhouseFi（机构级稳定币资金管理与金库服务商，产品成熟运营，非极早期打新。）, @reservoir_xyz（收益金库产品已上线多月（Agua 金库运行 4 个月），属已上线老项目，近期无新发行。）, @DAPEPEPEI（个人交易者账号，内容为追 memecoin（$sakura/$punch）与情绪化发帖，非项目官号。）, @rgXser（这是Ordinals/NFT创作者的个人账号，当前只讨论安全与艺术话题，没有项目代币或mint预告。）, @FantasyWhales（这是AI生成的行情解读机器人，不是项目官号，也没有任何早期参与机会。）, @madebyshun（这是个人开发者账号，主要分享Base生态建设与QuadraComputer开发进展，未发布代币或mint预告；按规则，个人号与基础设施项目不收录。）, @perptools（这是DEXTools旗下的永续合约DEX，已上线现货与推荐返佣等成熟功能，不属于极早期可参与项目。）
- 404/失效 (1): @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R2937)：ufNext=1399, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['台子/Meme']
