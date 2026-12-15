# RESULT R2998

- 时间：2026-12-15 13:56 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 145（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 18.631 -> 18.441 | spendUsdEst≈0.1430
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1332 -> 1382 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=61 nonNft=56 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=50)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=378, bytes=2818956)

## 新收录 (0 张)

- 无新增收录

## 观察 / 拒绝

- watch (3): @clankerterminal（创建仅1天即8.4k粉的AI人格号，但无官网、无代币、无铸造/白名单/开放申请等官号预告，先列观察，待出现参与入口再定。）, @TollyLabs（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 官号极早期发布 Bitcoin RGB 原生 launchpad，signet 测试网已开放且可参与，符合官号+极早期可参与。）, @GIWA_by_Upbit（命中基础设施/Marketplace 规则兜底转 watch | DS原判: Upbit官方L2链GIWA，主网尚未上线、仅测试网仍在运行可参与，官方自证未发币，属极早期。）
- reject (31): @Oliver6768（非加密AI视频产品公司号（ConvergeAI），无代币、空投或白名单等可参与预告，不属打新范围。）, @0xhimark（个人meme/交流号，仅发 milady 梗图与“再来一个launchpad”式调侃，无自有项目或可参与预告。）, @realfi_co（USDrf/sUSDrf 已在以太坊等上线并有 APY、市值与 Token Terminal 数据，属已发币成熟项目，非极早期打新。）, @nado3capital（仅发 $zec/$btc/$sol 技术分析的个人交易号，40粉，无项目发行或可参与预告。）, @BitshiftEnt（voxel/体素游戏工作室账号，游戏类明确不收，且无代币、铸造或白名单预告。）, @iiamjeph（AI内容创作者/KOL号，发GPT视频演示与第三方推广，非项目官号，也无铸造或白名单预告。）, @jpomie（PayPal支付业务高管的个人观点号，讨论代理支付经济，无项目发行或可参与预告。）, @robertjfclarke（个人号，内容为 @Satflow/@QbitDotOrg 既有产品与 Ledger 安全事件评论，非极早期新盘或可参与发行。）, @divikkk1（$LAST 已在 pumpfun 发行并锁仓、已上线交易，属已发币项目；且为个人号，不符合极早期未开盘。）, @LayerZero_Labs（LayerZero 已发币上线的成熟项目，非极早期打新。）, @bitflow（Bitflow 为 Stacks 上成熟 DEX，产品已上线运营，非极早期。）, @Keepcaseapp（非加密消费应用（蓝光收藏 App），无链上/代币参与，仅普通产品 waitlist。）, @Se_gunMM（个人账号转发挖矿推荐链接，非项目官方号。）, @crypto_ninjas（加密新闻媒体号，非项目官方，纯资讯解读不收。）, @pantheonvaults（Pantheon 已上线 90+ Creator Index Vaults，运营中非极早期打新。）, @caleb_banister（LayerZero 联合创始人个人号，非新项目官方号。）, @GraniteBTC（Granite 为已运营的比特币借贷协议，Points 已启动，非极早期。）, @arilitan（个人账号（前 LayerZero COO），非项目官方号。）, @PinkBrains_io（这是 DeFi 研究型媒体、创作者工作室账号，发布了 9674 条推文；内容为市场周报和长文分析，并非新项目官号。）, @amiasmg（这是 QED Investors 合伙人的个人号，仅有 4 条原创推文，内容关于金融科技投资，无任何项目预告。）, @QEDInvestors（这是老牌 fintech 风投机构官方号，内容为行业报告和论坛宣传，没有代币或打新事件。）, @VelarBTC（Velar 是已上线多时的比特币 DeFi 协议，其代币 VELAR 已在流通；近期推文为 PerpDEX 被攻击的事故公告，属于老项目，不收录。）, @Bakxys（这是 LayerZero Labs 商务负责人（CBO）的个人号，推文主要是转推和宣传 ATLAS 上线，不是新项目的发行官号。）, @one_bns（BNS 是 Stacks 上已运行多年的比特币身份协议（从 2023 年开始），其名称 NFT 与代币早已发售，近期只有常规运营内容，没有新发行预告。）, @blakecduncan（这是 Alchemy 工程师的个人号，内容为技术讨论和政治新闻，没有项目发行或 Mint。）, @ArkadikoFinance（Arkadiko 是 Stacks 上自 2021 年运营的老牌稳定币抵押协议，USDA 已流通；内容为 vault 使用提醒，没有新发行。）, @LoopScale（LoopScale 是已上线并多次处理安全事件的 Solana 借贷协议（2021 年创建），不是极早期项目。）, @HalseyHuth（这是 MoonPay 和 PayBox 的个人号，内容为 AI 与 agent 支付技术讨论，不是新项目的发行官号。）, @PayBox（已上线的AI Agent钱包/支付产品（多端可用），无新代币、mint或预售动作，非极早期打新标的。）, @omniriskio（仅发布AI链上风险情报与市场观点，无代币发行、mint或预售线索，非打新标的。）, @ryanzarick（LayerZero联创个人号，ATLAS/Zero已上线且ZRO已发币，属个人号+老项目，非极早期。）
- 404/失效 (3): @1, @marygooneratne, @Segunmm
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R2999)：ufNext=1382, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['Elysium']
