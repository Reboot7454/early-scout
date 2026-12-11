# RESULT R2802

- 时间：2026-12-11 10:37 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 153（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 15.176 -> 15.024 | spendUsdEst≈0.1510
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 883 -> 933 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=55 nonNft=50 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=58)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=406, bytes=3261479)

## 新收录 (0 张)

- 无新增收录

## 观察 / 拒绝

- watch (0): 无
- reject (34): @studwud（链游《The Crypt》预热，属游戏类不收且无打新/铸造信号）, @Tomooze_（无官号原创内容，仅转推，无法确认项目或预告）, @longwoodlabs（老牌game-fi工作室，游戏类不收且无原创打新预告）, @YabThem（个人KOL号，主打关注与广告位，非项目官号）, @lvvpumpy（交易喊单KOL，非项目官方，推广他人meme）, @0xTheEye（个人交易喊单号，发他人代币代码，非项目官方）, @jessicawu（AI企业Sola联创个人号，非加密打新项目）, @zhygis（个人号，讨论AI工具与工作流，非加密项目）, @kellyjgreer（投资/算力领域个人号，评论为主，非项目官方）, @taylormalfitano（个人研究号，发布AI/能源宏观展望，非加密打新）, @LayerZero_Labs（LayerZero 官方号，ZRO 早已发币上线，属成熟项目增持公告，非极早期可参与打新。）, @Dogepay_DRC20（$DPAY 为 2023 年已发行的 Doge DRC-20 老币，当前只是 DPAYMARKET 产品迭代，非极早期新发行。）, @FireblocksHQ（机构级托管/基础设施公司，无任何代币发行或早期参与机会。）, @RogueInfra（已上线的 Zcash 矿池服务推广，属运营中的挖矿基础设施，非极早期可参与发行。）, @AFSAFETY（美国空军安全中心官方号，与加密完全无关，属撞名误捕。）, @caleb_banister（LayerZero 联创个人号，日常闲聊无项目预告，个人号不收。）, @arilitan（个人号（前 LayerZero CPO），仅转推与生活内容，无项目发行线索。）, @amiasmg（QED 合伙人个人号，讨论 fintech 与 AI，无任何项目发行或参与入口。）, @EtchytheAlpaca（Etchy 发射台吉祥物币，10 月已发行并在二级市场交易，属已上线 meme，非极早期。）, @QEDInvestors（老牌 fintech 风投机构官号，仅发布行业报告与活动，无任何早期发行。）, @Bakxys（LayerZero CBO 的个人号，非独立极早期打新项目，官号仅发布公司进展。）, @blakecduncan（Alchemy 工程师个人号，讨论加密政策与签名方案，非极早期打新项目。）, @LoopScale（已上线运行的 Solana 借贷协议，属老项目/DeFi 基础设施，非极早期可参与打新。）, @HalseyHuth（Moonpay/Paybox 建设者个人号，AI/加密日常分享，非极早期打新项目官号。）, @PayBox（已上线的 AI Agent 钱包/支付产品，多端可用，属成熟产品非极早期打新。）, @newonpolsia（Polsia 平台用户播报号，内容是各类AI小工具介绍，非加密打新项目官号。）, @flarememecoins（Flare 表情币检视/链上数据工具号，属科普分析类，非项目方打新官号。）, @wheretogow（个人交易KOL号，喊单Elysium各类代币，非项目官方号，也无新部署公告。）, @xmaquina（成立较久的机器人资产 DAO，RCM 协议为成熟项目产品发布，非极早期可参与打新。）, @ryanzarick（LayerZero 联合创始人兼 CTO 个人号，发布公司/Zero链进展，非独立极早期打新项目。）, @artificiallyinu（$AI 已在 Robinhood Chain 上线交易，属于已发币的 NVDA 概念 meme，不是在极早期仍可参与的阶段。）, @OrdDropz（BTC Ordinals 发射台与市场，官号仅有成交晒图，项目已运营一年多、无新 mint 预告，并非极早期。）, @Etchy（香港视频/娱乐创业者个人号，发帖全是 Instagram 与 Collab Asia 日常，与加密打新无关，且与 Etchy 发射台同名但不是同一人。）, @SteakhouseFi（面向机构的 Morpho 金库策略与咨询方，属于成熟 DeFi 基础设施，已获 S&P 评级，不是极早期项目。）
- 404/失效 (3): @hapecorp, @undrvalued, @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R2803)：ufNext=933, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['GO盘']
