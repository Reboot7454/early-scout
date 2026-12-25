# RESULT R3466

- 时间：2026-12-25 11:46 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 147（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 114.786 -> 114.781 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 1, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2913 -> 2963 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=53 nonNft=51 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=47)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=424, bytes=2992920)

## 新收录 (3 张)

- fluxinkxyz｜FLUXINK｜@fluxinkxyz｜打新｜focus:false｜links.x=https://x.com/fluxinkxyz｜极早期官号（60关注、4互关、14推、12-25新建），官网已发$FLUX合约并官宣“coming soon”，Solana→Ink一比一映射仍可参与注册，属合规代币首发。
- marmot-meme｜Marmot.meme｜@marmot_meme｜台子/Meme｜focus:false｜links.x=https://x.com/marmot_meme｜BNB Chain 新L1生态极早期 meme 发射台（436关注、28推、官网marmot.vip），首个测试合约mUSD已上Devnet-3，尚未开盘仍可参与，按BNB生态发射台规则收录。
- wrapped-2026｜Onchain Wrapped｜@Wrapped_2026｜打新｜focus:false｜links.x=https://x.com/Wrapped_2026｜官号 12-23 新建、仅 3 条原创即发布免费 mint 预告，官网可查且 12-31 前仍可参与。

## 观察 / 拒绝

- watch (3): @SUPERQURVE（12-24 新建、0 推文、0 关注，无官网、无简介、无 media，无法核验项目定位，暂列观察待首条官宣。）, @arbarbhype（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 12-24 新建官号自称在 Enter Elysium 上做套利基础设施，属项目自己的官推、极早期且尚未发币仍可参与，按新门槛收录（文案风险标红）。）, @itsgleninnit（Ink/Payward 员工个人号放出打码「coming soon」传闻帖，但非项目官方号且项目名未公开，按第三方线索列观察不建卡。）
- reject (28): @SarahKHeck（Anthropic 政策负责人个人号，只谈 AI 治理与政策，无任何项目发行或参与入口。）, @sco8tio（个人开发者增长号，内容为 X 涨粉复盘与 AI 提示词，无任何代币或铸造线索。）, @AnikiCrypto（印尼加密个人定投号，内容是每日买 BTC/XAUT 与 LP 打卡，无项目方或发行预告。）, @codyreim247（亚利桑那州众议员政治账号，内容为 AI 立法，与加密打新完全无关。）, @chiefgrug（Nockchain 运营/NatCompute 创始人个人观点号，谈媒体理论与公司评论，无新发行或可参与活动。）, @adamcandoit（MIT AI 安全研究者个人号，内容为学术与导师招募，无加密项目或发行线索。）, @StephenLCasper（哈佛 AI 治理学者个人号，发论文与立法文档，无任何代币或铸造活动。）, @clanker_world（已上线成熟代币发射平台，累计发射超150万枚代币，有3.7万关注，并非极早期新项目。）, @streetethics_（音乐厂牌、播客与服饰品牌账号，与加密打新无关。）, @amiasmg（QED Investors 合伙人的个人号，发布Fintech观点，并非项目官号。）, @zodl_app（Zcash 官方钱包产品号，已成熟运营并发布版本更新，并非极早期新项目。）, @QEDInvestors（全球Fintech风险投资机构的官方号，发布行业报告，不是打新项目。）, @Bakxys（LayerZero Labs 高管个人号，且 ATLAS 已正式上线，并非极早期新项目。）, @LayerZero_Labs（LayerZero 主体已成熟且 $ZRO 已流通，该号仅2条推文，内容为国库增持公告，不属极早期打新。）, @blakecduncan（Alchemy 工程师个人号，内容为以太坊开发与AI观点，无项目发行信息。）, @kaepora（应用密码学者 Nadim Kobeissi 个人号，发论文与技术评论，非项目打新。）, @LoopScale（Solana 上已上线的借贷协议官号，发产品运行更新，属老项目。）, @commonwarexyz（Rust 密码学/共识基础设施库官号，属基础设施类，不收费。）, @HalseyHuth（PayBox 建设者个人号，内容为 x402/agent 讨论与招聘转介。）, @PayBox（已上线多端 AI Agent 钱包产品，无代币首发或预售动作。）, @kleffew94（x402 合著者 Kevin 个人号，谈 agent 界面与工具，非项目号。）, @Dialectic_Group（加密对冲基金/VC 机构号，发布研究与 DeFi Bench 活动，非打新项目。）, @caleb_banister（LayerZero 联合创始人个人号，只发零星玩笑贴，非新项目官号。）, @hryhorii77（Base 上 afterbook 建设者个人号，产品已在运行，非极早期发行。）, @arilitan（前 LayerZero 高管个人号，原创仅 2 条（企鹅冷知识、旧投资感慨），无任何项目官号预告或可参与入口，非打新标的。）, @PairSync（配对交易统计数据的 AI 数据服务（MCP+REST），面向股票与 HL 永续，非代币首发/挖矿/发射台，无 mint 或可参与额度。）, @omniriskio（AI 风控情报内容营销号，最新内容停留在 6 月，通篇心法式文案，无项目落地、无 mint/白名单或可用产品入口。）, @Eric17_ETH（个人号批量复制粘贴调用 clanker 发同名仿盘代币（含 10% 买卖税），属已发币的 meme 刷量行为，非项目官方预告，风险高。）
- 404/失效 (2): @marygooneratne, @twinlockfun
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3467)：ufNext=2963, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['台子/Meme']
