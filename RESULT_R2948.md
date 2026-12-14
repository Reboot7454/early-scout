# RESULT R2948

- 时间：2026-12-14 12:31 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 141（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 29.909 -> 29.749 | spendUsdEst≈0.1390
- smartFollow: {"calls": 18, "newHits": 12, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1949 -> 1999 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=54 nonNft=50 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=46)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=385, bytes=2847316)

## 新收录 (1 张)

- octanebtc｜Octane｜@octanebtc｜台子/Meme｜focus:false｜links.x=https://x.com/octanebtc｜官号2026-12-07新建、仅12推，自建域名与演示视频，每个比特币区块开新mint，仍可参与

## 观察 / 拒绝

- watch (0): 无
- reject (33): @AceApes_（该账号是个人KOL号，只发布Solana meme的喊单和CA，不是项目官方账号）, @SolWhaleX80（该账号是2012年建立的老个人号，只对GLOAM、QUILL等已发币项目喊单，不是项目官方账号）, @Antanamon（该账号是带推荐码的个人返佣号，只喊单，并非项目官方账号）, @scaling_robots（该账号是美国工厂机器人硬件公司，只发招聘创始人工程师帖，无代币或公募安排）, @nostrface（Nostr与BitTorrent上的开源模型基础设施，无代币发行或打新参与入口）, @musio（虚拟乐器订阅产品的营销号，与加密打新无关）, @valkai（生命科学Agent系统公司，近期推文只在招人，无代币或发行安排）, @KaonBrain（神经解码生物科技公司，只发播客与招聘内容，无代币或打新）, @SparklingAI（交易App已上线运营，仅预告节日活动，无代币首发或打新参与点）, @santahatgp（已发币上线且为多周期老项目，非极早期打新）, @hypurrworld（游戏类项目，按规则不收）, @perptools（已上线perp DEX，非极早期）, @OrdiLinkTrade（已发币上线并有回购销毁，非极早期）, @Himpool_（挖矿池类，非打新项目）, @crypto_ninjas（新闻媒体号，纯CAS20科普解读不收）, @LayerZero_Labs（LayerZero官方实体，非打新）, @TheSuitedApes（已发NFT老项目，非极早期打新）, @tradeparagon（已上线交易前端，非打新）, @Outcomexyz（已上线预测市场，非极早期）, @caleb_banister（LayerZero 联合创始人个人号，非打新项目官号）, @arilitan（LayerZero 前 COO 个人号，无打新内容）, @entropyIO（已上线交易平台，非极早期打新）, @Borsa_HL（已上线 Hyperliquid 前端，非极早期打新）, @amiasmg（QED 投资人个人号，非项目官号）, @IntelTrade（已上线 Hyperliquid 数据终端，非打新）, @QEDInvestors（风投机构号，非打新项目）, @HyperliquidR（研究机构号，非打新项目）, @Bakxys（LayerZero CBO 个人号，非打新）, @blakecduncan（Alchemy 工程师个人号，非打新项目）, @Spiko_finance（已有$3.25bn AUM与14117客户的合规代币化货币基金平台，成熟上线，非极早期打新。）, @LoopScale（Solana链上订单簿借贷协议已上线运营，且近期遭攻击暂停部分金库，非极早期打新。）, @HalseyHuth（个人账号0xHalsey.eth（Moonpay/Paybox从业者），非项目官号，不收录。）, @PayBox（面向AI Agent的钱包/卡产品已上线iOS/Android/Desktop/Web，属成熟基础设施，非极早期打新。）
- 404/失效 (1): @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R2949)：ufNext=1999, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['Elysium']
