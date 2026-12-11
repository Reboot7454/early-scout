# RESULT R2836

- 时间：2026-12-12 04:31 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 149（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 8.977 -> 8.818 | spendUsdEst≈0.1470
- smartFollow: {"calls": 18, "newHits": 2, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2583 -> 2633 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=66 nonNft=61 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=54)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=424, bytes=3107160)

## 新收录 (1 张)

- keystone-btc｜Keystone｜@Keystone__btc｜台子/Meme｜focus:false｜links.x=https://x.com/Keystone__btc｜全新比特币锚定 Raydium 发射台官号，创建即日发布上线预告，极早期且仍可参与发射，入台子/Meme。

## 观察 / 拒绝

- watch (2): @foryoustd（NFT艺术家号，转发他人free mint信息，非自身项目官号）, @Rzndao（NFT抽奖/GTD分发号，非自身项目官号，仅推广他人free mint）
- reject (31): @smooothoor（个人开发者账号，仅讨论AI代理工具，无打新/发射台项目）, @kaleb0147（个人KOL号，仅转推他人项目）, @woodiesfnf（Solana meme喊单小号，已发币上线，非极早期打新）, @HateVcee（个人闲聊号，无项目信息）, @fdnlabs（零推文空号，无任何可核实信息）, @mimoanon（个人KOL喊单Litecoin，非项目官号）, @TAIKY0KU（个人NFT收藏者号，非项目官号）, @S0nny_CrOckett（个人Ordinals收藏者号，非项目官号）, @BreathOfEstova（Monad 上的像素 MMORPG 游戏，公测 Alpha 已上线，属老游戏项目不收。）, @crypto_ninjas（研究型资讯媒体号，CAS20 仅为新闻解读，媒体/KOL 不收。）, @QMSNetwork（后量子 Layer-1 公链基础设施，测试网已上线，基础设施类不收。）, @trnchfun（交易终端工具，已上线运行，属基础设施/工具类不收。）, @caleb_banister（LayerZero 联合创始人个人号，非项目官号不收。）, @firstholder_eth（代铸造免费 NFT 的服务号，非项目方首发，不收。）, @arilitan（LayerZero 前高管个人生活号，非项目官号不收。）, @Dogepay_DRC20（$DPAY 为 Doge 上已发行 DRC-20 代币，早已上线不收。）, @amiasmg（QED 投资人个人号，LayerZero 关联仅为前高管，非项目官号不收。）, @QEDInvestors（老牌金融科技VC机构，发布行业报告非加密打新，非极早期可参与项目。）, @Bakxys（LayerZero Labs高管个人号，非独立项目官号。）, @TheMiningGuySA（南非实体矿业个人号，与加密打新/PoW无关。）, @LayerZero_Labs（LayerZero老牌项目，ZRO已发币上线，非极早期。）, @miningchamp（已上线的矿池聚合分析平台，属基础设施工具非打新发射。）, @blakecduncan（Alchemy开发者个人号，讨论后量子密码非项目打新。）, @LoopScale（老牌链上信贷协议已上线运营，非极早期打新项目。）, @HalseyHuth（PayBox/Moonpay开发者个人号，非独立打新项目官号。）, @PayBox（AI钱包产品已全平台上线运营，非极早期可参与打新。）, @ZeroKnownHQ（定位为Robinhood Chain代币安全扫描基础设施，非对外的打新/meme发射台。）, @flarememecoins（Flare 链上 meme 币数据核查/分析服务，非打新项目、无 mint，属基础设施/媒体类，不收录。）, @newonpolsia（Polsia 平台自动播报新用户的机器人号，非加密打新项目、无代币发行，不收录。）, @omniriskio（AI 加密风险情报分析工具，非打新资产、无发行可参与，属基础设施/分析类，不收录。）, @ryanzarick（LayerZero 联创个人号，个人号不收；ATLAS/Zero 均已上线，非极早期可参与发行。）
- 404/失效 (2): @Kaleb, @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R2837)：ufNext=2633, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['台子/Meme']
