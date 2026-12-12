# RESULT R2866

- 时间：2026-12-12 19:31 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 152（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 43.658 -> 43.496 | spendUsdEst≈0.1500
- smartFollow: {"calls": 18, "newHits": 3, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 966 -> 1016 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=52 nonNft=45 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=57)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=433, bytes=3011526)

## 新收录 (1 张)

- use-heartbeat｜Heartbeat｜@use_heartbeat｜台子/Meme｜focus:false｜links.x=https://x.com/use_heartbeat｜Solana 极早期发射台，官号活跃、有独立官网，仍可参与

## 观察 / 拒绝

- watch (0): 无
- reject (33): @ReedAlbergotti（Semafor 科技记者个人号，非加密项目）, @Hector001X（NFT 收藏者个人号，仅申请他人项目白名单）, @morenatiyahh（模特/创意人个人号，与加密无关）, @yaowenjiaozi_（KOL/社区管理员个人号，非项目官号）, @galenlowkey（个人创始人账号，仅阐述高杠杆永续理念，无独立项目信息）, @CalypsoMeme（已上 pump.fun 并发币上线，错过极早期）, @IMDK312（交易员 KOL 个人号，仅喊单早期币）, @ittaia（分布式计算研究者个人号，科普博客，非项目）, @Graham_008（交易员个人号，仅喊单 $PAYAI）, @BreathOfEstova（Pixel MMORPG 游戏且 Public Alpha 已上线运营，游戏与已上线项目不收。）, @crypto_ninjas（加密新闻/研究媒体号，仅解读 CAS20 等标准，属媒体科普不收。）, @playcambria（浏览器 MMO 游戏，$RSGP 已发币上线并上架 OpenSea，游戏且已上线不收。）, @Dogepay_DRC20（Doge 上 DRC-20 代币 $DPAY 已发币多年的老项目，非极早期不收。）, @rwaperp（RWA 永续合约交易平台，已上线运营并进入 reduce-only 模式，非打新项目。）, @lakzonevn（聚合他方 Daily Mint Drops 的 alpha/KOL 播报号，非自身极早期项目官号。）, @LayerZero_Labs（成熟基础设施协议官方号，无新打新动作，基础设施不收。）, @caleb_banister（LayerZero Labs 联合创始人个人号，个人号不收。）, @arilitan（前 LayerZero COO 个人号，非项目官号且无打新预告。）, @amiasmg（QED Investors 合伙人个人号，投资/个人身份，非项目官号。）, @QEDInvestors（全球金融科技VC机构，非极早期加密打新项目，无法参与）, @Bakxys（LayerZero CBO个人账号，非项目官号发布打新）, @blakecduncan（Alchemy个人开发者账号，非极早期项目官号）, @LoopScale（已上线的链上借贷协议，非极早期打新项目）, @HalseyHuth（Moonpay/Paybox个人开发者账号，非项目官号发行）, @PayBox（已上线多端AI Agent钱包产品，非极早期打新）, @flarememecoins（Flare生态meme币数据核查/资讯账号，非发行项目官号）, @ZeroKnownHQ（Robinhood Chain代币安全基础设施，属基础设施类不收）, @omniriskio（AI加密风险情报分析工具，非极早期打新项目）, @TheDiamondLiss（NFT项目合作经理个人账号，非项目官号发行）, @OndoPerps（Ondo 旗下代币化股票永续合约平台已上线交易，非极早期、无 mint/预售）, @OrdDropz（Ordinals 发射/交易平台已运营，官号近期仅转推，无新 mint 预告）, @ryanzarick（LayerZero 联创兼 CTO 个人号，属个人账号，非项目打新）, @SteakhouseFi（机构级稳定币收益与金库策展商，已成熟运营多年，非极早期打新）
- 404/失效 (1): @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R2867)：ufNext=1016, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['台子/Meme']
