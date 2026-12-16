# RESULT R3040

- 时间：2026-12-16 11:28 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 144（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 152.746 -> 152.573 | spendUsdEst≈0.1420
- smartFollow: {"calls": 18, "newHits": 2, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 315 -> 365 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=54 nonNft=49 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=50)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=405, bytes=2857383)

## 新收录 (0 张)

- 无新增收录

## 观察 / 拒绝

- watch (2): @museoring（极早期官号(2026-11建号,tw=10)但仅转推无原创预告，先列观察）, @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: DogeOS 官方背书的极早期可编程代币发射台官号，11-11 新建仅 5 推、均在 Chikyū 测试网预热，仍可参与。）
- reject (32): @7earse（Karman Industries CEO 个人号，仅转推与纳斯达克报道，无打新/发射线索）, @yizzle_ev（体育预测市场交易员个人号，招聘交易员，非打新项目）, @sigdonator（预测市场交易员个人号，仅播客与活动分享，无打新线索）, @1stprompt（AI 开发者个人号，讨论开源模型与监管，非加密打新）, @thisisan_dy（个人号，仅转发他人 free mint 白名单链接，非项目官号）, @getmintmoney（支付公司官号，已运营的支付服务，非极早期打新项目）, @smolemaru（已发币老项目艺术家个人号($zaibatsu/$TACHI)，非极早期）, @dumbnamenumbers（EIP-8182 作者、Facet 联合创始人个人号，讨论隐私协议，非打新）, @AndrewSchoen（NEA 投资人个人号，发布 AllPurposeAI 融资，非加密打新）, @perptools（PERPTools 已正式上线运营（LayerZero Atlas 已 live、Spot/Points 已开），非极早期新项目。）, @realfi_co（RealFi 稳定币 USDrf/sUSDrf 已上线并有约 $3.2M 市值，非极早期、不可参与新发。）, @crypto_ninjas（加密新闻媒体/KOL 号，纯资讯报道，非项目方也无打新标的。）, @LayerZero_Labs（LayerZero Labs 官方公司号，ZRO 已发币多年，非极早期可参与项目。）, @caleb_banister（LayerZero 联创个人账号，非项目官方号，无打新信息。）, @ereborbank（已持牌并运营的美国银行（资产超 $80 亿、已有 NYSE 投资人），非加密极早期项目。）, @baltexio（隐私跨链兑换产品已上线（Personal 账户、BTC 返现已开放），非极早期可参与项目。）, @arilitan（LayerZero 前 CEO 个人账号，非项目官方号，无打新信息。）, @amiasmg（QED Investors 投资人个人账号，非项目官方号，无打新信息。）, @Dog_Planet_ERC（2021 年老项目，DP/DPC/DPS 已发币并在 Base 流通，属持续运营的挖矿/NFT 游戏，非极早期可参与打新。）, @QEDInvestors（QED 是老牌 fintech 风投机构，非打新项目方，也不存在可参与的早期发售。）, @nomorelabs（2023 年成立的链上艺术/Ordinals 集体，已持续销售运营，Comrades of the Hood 还延迟到明年，非极早期可参与。）, @Bakxys（LayerZero Labs CBO 个人号，非项目官号，个人观点不构成打新收录。）, @blakecduncan（Alchemy 工程师个人号，谈基础设施/密码学话题，属个人号与基础设施，不收。）, @LoopScale（Loopscale 为 Solana 成熟借贷协议，已上线运营并经历安全事件，非极早期可参与。）, @HalseyHuth（Moonpay/Paybox 团队成员个人号，非项目官号，个人观点不收。）, @PayBox（PayBox 为已上线的 AI Agent 钱包产品（iOS/Android/Web 已发布），4.5 万粉成熟项目，非极早期。）, @flarememecoins（Flare 链上数据/行情核查类资讯号，非项目官号也无自身发售，仅转述 Kinetic 等第三方上线消息，属资讯媒体不收。）, @omniriskio（OmniRisk 为 AI 风控/行情分析内容号，推文为泛市场观点，无自身早期发售或可参与机会，属分析资讯类不收。）, @zkcodex（成熟钱包追踪/空投任务平台（2021年建号、674推、多产品已上线），非极早期仍可参与的新项目。）, @MaHaDi71Dm（个人 NFT 免费铸造/空投聚合 KOL 号，非项目官号，无自有项目发行。）, @BuildXrp（个人开发者号，BloxBroker NFT 已售罄上线，非仍可参与的极早期项目。）, @ryanzarick（LayerZero CTO 个人号，ATLAS/Zero 已上线，属成熟基础设施非极早期打新。）
- 404/失效 (2): @giwa, @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3041)：ufNext=365, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['挖矿']
