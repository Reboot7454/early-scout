# RESULT R2938

- 时间：2026-12-14 07:31 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 149（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 31.679 -> 31.52 | spendUsdEst≈0.1470
- smartFollow: {"calls": 18, "newHits": 1, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1449 -> 1499 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=38 nonNft=34 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=54)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=394, bytes=2855796)

## 新收录 (2 张)

- jetjadeja｜tiny.xyz｜@JetJadeja｜打新｜focus:false｜links.x=https://x.com/JetJadeja｜创始人账号持续发布 tiny.xyz 内测预告，首日数据公开，仍可通过 DM 获取参与名额，属于极早期可参与项目。
- utopialaunch｜UTOPIA｜@Utopialaunch｜台子/Meme｜focus:false｜links.x=https://x.com/Utopialaunch｜官号自述极早期 Solana meme 交易台，纸面交易已上线，并预告接入 Elysium 代币交易，仍可参与

## 观察 / 拒绝

- watch (2): @edeyow（ZyperLabs 创始人个人号，持续发布铸造实测，但项目官号为 @ZyperLabs，且无代币或打新时点。）, @BankofSpanky（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 官号极早期（314 粉、2025-10 建号），Gravemint 上 NFT 仍在铸造、可参与）
- reject (30): @Temi_eo（摄影师兼 NFT 个人 KOL，内容是他人的 mint 与抽奖，无自有早期项目。）, @Lewis_burgess（自称交易员、创始人的个人号，仅一句「Let's talk」，无项目无官网。）, @asiangirlintech（线下社交活动与生活方式类个人号，@getofflinexyz 与打新无关。）, @tcoratger（以太坊基金会研究者个人号，讨论后量子密码学研究，属基础设施与研究内容。）, @mustafa01ali（Shopify 工程高管个人号，内容为 AI 工具与职业话题，无加密项目。）, @HadickM（Dragonfly 合伙人个人号，行业评论与安全话题，非项目官方账号。）, @alteperfect（NFT/KOL 喊单号，发文量极大且无自有项目或预告。）, @Amnaaach_（1/1 NFT 艺术家个人号，仅评论他人项目 $TINY，非项目官方账号。）, @LayerZero_Labs（LayerZero 官方号但 ZRO 早已发币上线，属成熟项目，非极早期新标的）, @crypto_ninjas（加密新闻媒体号，纯资讯与标准解读，非项目官号，不收）, @Apex_INU（pump.fun 上已公布 CA 并上线交易，属已发币 meme，非打新阶段）, @caleb_banister（LayerZero 联创个人号，无项目预告，个人号不收）, @arilitan（LayerZero 前 COO 个人生活号，无项目预告，不收）, @amiasmg（QED 合伙人个人号，讨论 fintech/AI，非项目官号）, @QEDInvestors（VC 机构官号，发布行业报告与活动，无打新标的）, @Bakxys（LayerZero CBO 个人号，ATLAS 已上线属既有业务，非极早期新标的）, @blakecduncan（Alchemy工程师个人号，讨论量子安全技术，无自家打新项目）, @LoopScale（链上信贷协议已上线运营并遭攻击，老项目非极早期）, @HalseyHuth（Moonpay/PayBox团队成员个人号，无独立新项目预告）, @PayBox（AI代理钱包已上架多端，成熟产品非极早期打新）, @newonpolsia（Polsia用户公告机器人，海量刷屏非项目官号预告）, @omniriskio（AI链上风险情报分析基础设施，非极早期打新项目）, @ryanzarick（LayerZero CTO个人号，讨论已上线项目非极早期新盘）, @OrdDropz（Ordinals市场已上线运营，老平台非极早期）, @EkuboProtocol（Starknet上成熟AMM，已上线多年非极早期）, @SteakhouseFi（机构级金库管理已成熟运营，非极早期打新）, @reservoir_xyz（DeFi 收益金库已上线运营数月，TVL 超过 2000 万，不是极早期项目，也没有新 mint 或预售可参与。）, @pecunfinance（$PEN 已发币上线并在 MontraXYZ 交易，代币销毁和迁移均已发生，属于已上线项目，不是可参与的极早期打新。）, @FantasyWhales（该账号自述为机器人，只发 $INIT、$SKR、$XMR 等已发币项目的行情解说，既非官方项目号，也不是早期发行。）, @DAPEPEPEI（个人交易号，内容为追涨杀跌和代币喊单，属 KOL 个人号，不符合官方项目号收录条件。）
- 404/失效 (1): @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R2939)：ufNext=1499, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['Elysium']
