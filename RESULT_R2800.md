# RESULT R2800

- 时间：2026-12-11 09:37 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 141（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 2、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 15.463 -> 15.323 | spendUsdEst≈0.1390
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 783 -> 833 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=57 nonNft=53 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=47)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=408, bytes=3274382)

## 新收录 (2 张)

- aegisflowrwa｜AegisFlow (HKTHVASS RWA)｜@AegisflowRWA｜打新｜focus:false｜links.x=https://x.com/AegisflowRWA｜BNB Chain CAS20 RWA 极早期协议官号，自有官网、尚未开盘
- robinwifhat｜RobinWifHat｜@RobinWifHat｜台子/Meme｜focus:false｜links.x=https://x.com/RobinWifHat｜官号自宣将发射台与 Suited Apes 合并，并公布即将开放的 NFT 免费 mint（GTD/FCFS 细则），仍可参与。

## 观察 / 拒绝

- watch (1): @hapecorp（官号0推文，仅Discord alpha-1出现，无任何官号预告或可参与信息）
- reject (31): @studwud（链游项目The Crypt，游戏类且非打新，官号仅一条介绍性长文）, @Tomooze_（个人号，全为转推无原创预告，非项目官号）, @longwoodlabs（老牌game-fi工作室，游戏类且非极早期打新）, @YabThem（个人KOL号，接广告推广，非项目官号）, @saurinx（个人开发者号，SpaceX员工，无项目打新预告）, @HyperWynn（零推文零关注空号，无任何信息）, @lvvpumpy（个人交易KOL号，讨论已发币项目，非极早期打新）, @0xTheEye（个人交易KOL号，讨论已发币meme，非项目官号）, @undrvalued（零推文小号，仅fomo.family链接，无官号预告）, @LayerZero_Labs（ZRO 已发币的成熟跨链协议官号，非极早期打新标的）, @FireblocksHQ（2019 年成立的机构级托管基础设施巨头，非极早期项目）, @AFSAFETY（美国空军安全中心官方号，与加密无关，关键词误报）, @caleb_banister（LayerZero 联创个人号，非项目官号）, @arilitan（前 LayerZero COO 个人号，非项目官号）, @amiasmg（QED 合伙人个人号，非项目官号）, @EtchytheAlpaca（已发币上线的 Solana/Runes meme 吉祥物，非极早期打新）, @QEDInvestors（老牌 fintech 风投机构官号，非打新项目）, @Bakxys（LayerZero 商务负责人个人号，非项目官号）, @blakecduncan（Alchemy 基础设施开发者个人号，只讨论后量子密码与监管，无自有项目打新动作。）, @LoopScale（已上线运营的 Solana 订单簿借贷协议，3.6 万粉且刚遭攻击，无新打新窗口。）, @HalseyHuth（MoonPay/PayBox 建设者的个人号，内容为 AI Agent 观点，非项目官推。）, @PayBox（已上架 iOS/Android/Web 的成熟 AI 钱包产品，4.5 万粉，无 mint 或预售。）, @flarememecoins（独立 Flare meme 币检查/数据科普号，自身不发币、无 mint，不可参与。）, @omniriskio（风险情报号，推文为模板化风控短句，无官网产品、无 mint 或参与方式。）, @xmaquina（已有 DAO 金库与多份季度报告的成熟 RWA 项目，RCM 为合格投资者私募且含证券限制，非公开打新。）, @TheSuitedApes（2024 年即上线且已有持有者的 NFT 项目，仅公布游戏合作与 litepaper，无新 mint 时间。）, @artificiallyinu（$AI 已发币交易并与 NVDA 挂钩，内容是财报追踪工具，属已上线 meme 币。）, @ryanzarick（LayerZero 联合创始人个人号；Zero、ATLAS 已上线，不属于极早期新项目官号）, @thenomadlabs（AI agent 产品且 $NOMAD 已上线发币，属已上线项目而非极早期打新）, @OrdDropz（Ordinals 发射台/市场，运营已满一年、时间线几乎全为转推无新预告，非极早期）, @Etchy（香港视频/娱乐/社媒创业者个人号，与加密打新无关）
- 404/失效 (1): @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R2801)：ufNext=833, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['挖矿']
