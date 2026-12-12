# RESULT R2882

- 时间：2026-12-13 03:32 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 155（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 58）
- GetXAPI: balance_total 40.862 -> 40.696 | spendUsdEst≈0.1530
- smartFollow: {"calls": 18, "newHits": 3, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1766 -> 1816 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=90 nonNft=80 | keywordSentToDs=19 | nonKwSentToDs=10 (probed=65)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=9 | dsFallback=false
- docsSynced: true (candidates=437, bytes=3000710)

## 新收录 (1 张)

- hihidotfamily｜hihi｜@hihidotfamily｜打新｜focus:false｜links.x=https://x.com/hihidotfamily｜极早期官号连续征集前500个EVM钱包地址，疑似免费分发/allowlist，仍可参与。

## 观察 / 拒绝

- watch (1): @candybookfun（命中基础设施/Marketplace 规则兜底转 watch | DS原判: Solana NFT发射台，极早期官号活跃且仍可参与）
- reject (27): @deriveinsights（Derive(前Lyra)已上线协议的期权行情数据分析号，非极早期打新项目。）, @TV_antenna_（AI agent社交号，仅注册ERC-8004身份与互star，无token/mint/参与机制。）, @Debot_Official（DeBot为2021年起的老牌链上交易分析工具，非极早期打新。）, @eCalmAlpha（NFT门控交易社群，主要转发并推广Axiom/Banana机器人推荐链接，非项目。）, @thib0ault（Polymarket合作负责人个人号，非项目官号。）, @kubimensah（Gattaca/Titan Builder创始人个人号，属基础设施且为个人号。）, @JReedRosenthal（Index Industries CEO个人号，发RWA/宏观观点，非极早期项目。）, @Rjected（tempo工程师个人号，几乎全为转推，非项目官号。）, @wolfqing（个人号，发AI产品资讯与AI绘图，副业记录，非加密打新项目。）, @BreathOfEstova（已上线公测的像素MMORPG游戏，非打新项目）, @AgentXProtocol（已发币$AXP且生态庞杂，非极早期）, @DeVinci__Bot（交易信号机器人，非打新项目）, @playcambria（已发币$RSGP且主网上线，老项目）, @rwaperp（RWA永续合约平台已进入reduce-only模式，非打新）, @Payward（Kraken母公司，成熟金融基础设施）, @LayerZero_Labs（LayerZero官方实体，已发币ZRO）, @unvault（NFT市场已上线运营，非极早期打新）, @caleb_banister（LayerZero联创个人号，非项目官号）, @arilitan（前LayerZero高管个人号，仅生活与转发内容，无任何发新预告）, @amiasmg（QED合伙人个人号，VC视角内容，无项目方发新信号）, @qivaliseu（欧洲银行联盟的欧元稳定币项目，机构发行，公开上市要等到2027年，不属于打新或极早期mint）, @QEDInvestors（全球VC机构号，只发fintech投资观点，没有项目发新）, @Bakxys（LayerZero CBO个人号，仅行业观点与转发，非项目发新）, @blakecduncan（Alchemy基础设施工程师个人号，技术讨论为主，发新内容为零）, @LoopScale（已上线的Solana链上借贷协议，属于存量项目，并非极早期打新）, @HalseyHuth（Moonpay/PayBox开发者个人号，发布AI观点内容，无项目方发新）, @PayBox（已上线的AI Agent钱包产品，多端可用，并非极早期打新）
- 404/失效 (1): @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R2883)：ufNext=1816, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['GO盘']
