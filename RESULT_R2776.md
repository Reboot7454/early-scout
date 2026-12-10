# RESULT R2776

- 时间：2026-12-10 22:07 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 137（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 5、Mentions 4 + 候选复核 64）
- GetXAPI: balance_total 18.488 -> 18.352 | spendUsdEst≈0.1350
- smartFollow: {"calls": 18, "newHits": 8, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2700 -> 2750 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=50 nonNft=42 | keywordSentToDs=24 | nonKwSentToDs=8 (probed=45)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=2 | dsFallback=false
- docsSynced: true (candidates=454, bytes=3538117)

## 新收录 (1 张)

- lamportbtc｜Lamport｜@lamportbtc｜台子/Meme｜focus:false｜links.x=https://x.com/lamportbtc｜官号新近连续发布量子安全 Solana 分叉与自建打新台公告，很早期且仍可参与

## 观察 / 拒绝

- watch (0): 无
- reject (31): @ej__rogers（个人VC账号，无项目官号预告，非打新对象）, @lerassalazar（个人CMO账号，日常闲聊无项目预告）, @BrandonNeal（个人投资人账号，无项目官号预告）, @0xburga（Gondi联合创始人个人号，非新项目官号）, @cornergirl999（个人生活号，无项目预告）, @stateroot（个人号，全为转推无原创预告）, @PerimeterCmpute（AI算力基础设施公司，非加密打新项目）, @socialflared（社媒增长/云手机服务，非加密打新项目）, @perpdotcity（已上线交易平台，非极早期新项目）, @LayerZero_Labs（LayerZero官方老项目，已发币，非打新）, @Nodemonkes（老牌 Ordinals 合集，已发币上线，非极早期打新）, @badbunnz_（mint 已于今日进行，非仍可参与的极早期）, @XClearDex（多资产永续 DEX，主网 12.12 上线，属已成型产品非极早期打新）, @trade_nyx（$NYX 已发币上线交易，非极早期）, @caleb_banister（LayerZero 联创个人号，非项目官号）, @HeronMarkets（Hyperliquid 内部 swap 市场，产品已上线，非极早期打新）, @arilitan（LayerZero 前 COO 个人号，非项目官号）, @basemintlaunch（Base 上已上线 launchpad，非极早期打新）, @RootwalletHQ（Solana 钱包已于 12.1 上线，非极早期打新）, @amiasmg（QED 投资人个人号，非项目官号）, @QEDInvestors（老牌 fintech 风投机构账号，没有自身打新或发币行为）, @Bakxys（LayerZero Labs CBO 个人账号，非独立打新项目）, @blakecduncan（Alchemy 员工个人账号，讨论抗量子签名等话题，无打新）, @LoopScale（已上线且有一定规模的 Solana 借贷协议，属老项目）, @HalseyHuth（MoonPay/PayBox 团队成员个人账号，非项目官号发新）, @PayBox（面向 AI Agent 的钱包产品，已上线且属基础设施，非打新）, @ryanzarick（LayerZero CTO 个人账号，宣传 Zero/ATLAS 上线，非打新标的）, @RwandaMinesB（卢旺达政府矿业监管机构账号，与加密打新无关）, @OrdDropz（Ordinals 发行/交易平台已运营多时，近期仅转发他方拍卖，无自身新盘）, @kinetiq_xyz（Elysium 已上线且为项目方母体，非极早期打新，Q4 投资人电话会不构成 mint/预售预告）, @SteakhouseFi（机构级稳定币收益/借贷基础设施，已成熟运营，非极早期打新项目）
- 404/失效 (1): @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R2777)：ufNext=2750, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['台子/Meme']
