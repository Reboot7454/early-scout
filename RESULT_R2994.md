# RESULT R2994

- 时间：2026-12-15 11:55 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 144（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 19.689 -> 19.498 | spendUsdEst≈0.1420
- smartFollow: {"calls": 18, "newHits": 6, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1132 -> 1182 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=57 nonNft=51 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=52)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=375, bytes=2815047)

## 新收录 (3 张)

- dauntlessllm｜Dauntless｜@DauntlessLLM｜打新｜focus:false｜links.x=https://x.com/DauntlessLLM｜项目官方号极早期（2026-12-14 创号、149 关注），将开源 AI 模型铭刻至 Solana 主网并已上线 ARK #0001-#0003，官网/ GitHub / 铸造地址齐全，仍在持续铭刻、可参与。
- bitcoindog08｜Bdog ($BDOG)｜@Bitcoindog08｜台子/Meme｜focus:false｜links.x=https://x.com/Bitcoindog08｜项目官方号极早期（2026-12-14 创号、19 推），明示为 $BDOG 唯一关联账号并公开合约地址，多图/视频预热中，仍可参与。
- axolotlrhd｜Axolotl｜@Axolotlrhd｜打新｜focus:false｜links.x=https://x.com/Axolotlrhd｜项目官方号（2026-12-14 创号）唯一推文即官号首发预告「COMING SOON on Robinhood Chain」并声明 Whitelist 名额有限，属极早期仍可参与的官号预告，按新门槛予以收录。

## 观察 / 拒绝

- watch (3): @uselystra（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 项目官方号极早期（2026-12-15 创号、52 关注），AI 闲置额度流动化产品已上线 6 个模型 reserve 与 Autopilot，$LYSTRA 在 Robinhood 链，开放集成、仍可参与。）, @TollyLabs（命中基础设施/Marketplace 规则兜底转 watch | DS原判: Bitcoin RGB 原生发行与 bonding curve 发射台，signet 测试网已上线并可用 faucet 参与，属极早期仍可参与的发射台，按规则收录。）, @GIWA_by_Upbit（命中基础设施/Marketplace 规则兜底转 watch | DS原判: Upbit 官方 L2「GIWA」官号，测试网已开放并可参与、主网明确未上线且无代币，属极早期可参与阶段，按新门槛收录。）
- reject (28): @iiamjeph（个人 AI 工具 KOL 账号，仅推广 GPT/AI 工具与自建 TG 频道，无自有项目、代币或任何发射预告。）, @RachelConlan（Solana 基金会 CSO 的高管个人号，仅发布基金会动态与行业观点，无自有打新项目或发射预告。）, @jpomie（PayPal 支付业务高管个人号，内容为 Agentic commerce 支付经济学讨论，无自有项目或代币。）, @Oliver6768（ConvergeAI CEO 个人号，仅推广 AI 产品（Covey/Framia/Combos），无代币、链上产品或发射预告。）, @0xhimark（个人号，发布 milady 图片与对旧项目（sanko/launchpad）的调侃，无自有项目或新发射预告。）, @realfi_co（RealFi 稳定币项目已正式上线运营（sUSDrf 市值约 $3.2M、周度 APY 分发、已在以太坊部署），属成熟已上线项目而非极早期。）, @LayerZero_Labs（LayerZero 已发币上线的官方机构号，推文仅为 $ZRO 增持公告，非极早期新项目。）, @bitflow（Stacks 上成熟 DEX，产品长期运营并多次活动，非极早期项目。）, @crypto_ninjas（加密新闻研究媒体号，仅转发报道与解读（含 CAS20 解读），非项目官号。）, @pantheonvaults（已运营 90+ Creator Index Vault 且有多枚代币流通，属已上线成熟项目，非极早期。）, @caleb_banister（LayerZero Labs 联合创始人个人账号，无项目发行信息。）, @GraniteBTC（Bitcoin 借贷协议已上线运营并运行积分计划，属成熟协议，非极早期。）, @arilitan（LayerZero 前 COO 个人账号，多为转推，无项目信息。）, @PinkBrains_io（DeFi 研究型内容工作室/KOL 账号，以周报与研报为主，非项目官号。）, @amiasmg（QED Investors 合伙人个人号，以转推与观点为主，非项目方。）, @QEDInvestors（老牌金融科技风投机构号，只发行业报告与直播，无任何打新、mint 或预售动作。）, @VelarBTC（比特币 DeFi 老项目，$VELAR 已流通且 PerpDEX 曾被掏空，非极早期可参与标的。）, @Bakxys（LayerZero 高管个人号，只转推公司动态与个人观点，非独立新项目官号。）, @one_bns（Stacks 上老牌 BNS 域名身份项目，代币与产品早已上线，无新增预售或 mint。）, @blakecduncan（Alchemy 员工个人技术号，讨论后量子签名与政策，非打新项目官号。）, @ArkadikoFinance（2021 年上线的 Stacks 稳定币协议，产品成熟，近期无任何新发射或预售。）, @LoopScale（已上线的 Solana 借贷协议，规模成熟且多次遭攻击暂停，不属于极早期。）, @HalseyHuth（个人号（MoonPay/PayBox 成员），发行业观点与转推，非独立项目官号。）, @PayBox（已上线多端产品的 AI Agent 钱包支付工具，无代币、预售或 mint 计划。）, @omniriskio（链上风险分析工具号，内容多为交易心法短句，无代币、预售或参与入口。）, @ryanzarick（LayerZero 联合创始人兼 CTO 的个人号，且 ATLAS/Zero 已上线、ZRO 已发币，非极早期新项目。）, @zkcodex（已上线运营的多链钱包追踪/任务平台，无新代币发射或 mint 事件，非极早期打新，且官号近月停更。）, @stx（已改名迁移至 @tenero_io 的 Stacks 交易工具老号，官号几乎只转推、无新发射或可参与事件。）
- 404/失效 (3): @1, @giwa, @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R2995)：ufNext=1182, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['打新']
