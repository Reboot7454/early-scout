# RESULT R2822

- 时间：2026-12-11 20:37 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 143（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 12.044 -> 11.894 | spendUsdEst≈0.1410
- smartFollow: {"calls": 18, "newHits": 2, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1883 -> 1933 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=54 nonNft=47 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=48)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=429, bytes=3173494)

## 新收录 (1 张)

- civviesart｜civvies｜@civviesart｜打新｜focus:false｜links.x=https://x.com/civviesart｜全新官号(0推/15粉/当日建)，简介明确2,992盲盒以太坊mint且Discord bot铸造，极早期仍可参与。

## 观察 / 拒绝

- watch (0): 无
- reject (33): @flowdesk_co（2020年成立的机构级流动性/OTC做市商，非极早期打新项目。）, @Sonar_Trade（自动化交易隐私金库平台已上线并接入Elysium，属已运营产品而非极早期打新。）, @nick_pennie（Helius联合创始人个人号，基础设施人物，非项目官号打新。）, @0xSehaj（Veranta创始人个人号，项目已发币($AVNT)并公开上线。）, @CreativeJack（创作者个人号，机器人网红内容，非加密打新项目官号。）, @qwerky8888（个人号，炒币/挖矿日常，非项目官号。）, @o2dotapp（Fuel链上现货CLOB及o2 Turbo交易产品已上线运营，非极早期打新。）, @michlimlim（Flint CEO个人号，营销科技非加密打新。）, @iltenahmet（AI创业者个人号，讨论AI/时政，无加密打新。）, @pennywhaleio（已上线277天、有价格与挖矿收益，属老项目非极早期打新）, @CallPutApp（已上线运行的期权协议，非极早期打新）, @Dogepay_DRC20（已发币的DRC-20老项目，非极早期）, @crypto_ninjas（新闻资讯媒体号，非项目官号）, @DuneFennec（空账号无任何内容与预告）, @caleb_banister（LayerZero联创个人号，非项目官号）, @zimawallet（Sui钱包产品号，非极早期打新）, @arilitan（LayerZero前高管个人号，非项目官号）, @BitcoinPuppets（已发币的BTC NFT老项目社区号）, @amiasmg（投资人个人号，非项目官号）, @QEDInvestors（老牌 fintech 风投机构，非极早期打新项目，且已成立多年。）, @lakzonevn（NFT/空投 alpha 聚合号，只转述第三方 mint 日历，非项目自身官号发行。）, @Bakxys（LayerZero Labs 高管个人号，非项目官号。）, @LayerZero_Labs（LayerZero 已发币老项目，非极早期。）, @blakecduncan（Alchemy 工程师个人号，非项目官方发行主体。）, @LoopScale（已上线借贷协议，规模成熟且近期遭攻击，非极早期打新。）, @HalseyHuth（Moonpay/PayBox 相关人员个人号，非项目官方发行主体。）, @PayBox（面向 AI Agent 的钱包基础设施成熟产品，非极早期打新。）, @flarememecoins（独立 meme 币检查/分析工具号，非项目自身打新发行。）, @omniriskio（加密风险情报分析工具号，非项目自身打新发行。）, @taiyang555（个人KOL推广号，非项目官方推特，且TapeOut挖矿已上线，非极早期仍可参与。）, @Larpcheckbot（官方号但$LARPCHECK代币已在Solana上线、产品多周迭代成熟，非极早期。）, @ryanzarick（LayerZero CTO个人号，ATLAS/Zero已上线，属个人号且项目非极早期。）, @Frogtoshi_（Bitcoin Frogs创作者个人号，项目已成熟稳定，非极早期仍可参与打新。）
- 404/失效 (1): @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R2823)：ufNext=1933, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['GO盘']
