# RESULT R3780

- 时间：2027-01-01 02:31 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 145（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 108.219 -> 108.212 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 2, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 3028 -> 3078 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=52 nonNft=43 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=45)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=401, bytes=3010225)

## 新收录 (0 张)

- 无新增收录

## 观察 / 拒绝

- watch (2): @swarmiumio（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 官号成立于 2026-12，fwing 仅 3，明确部署在 Elysium 链 99901，开源，可免钱包直接运行，属 Elysium 生态极早期可参与项目。）, @luciaprotocol（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 官号自宣 Season 1 空投活动进行中、闭测可加入、TGE 在 Q1 2027，尚未开盘且仍可参与，按新门槛收录。）
- reject (32): @ashleywolf（个人开源博主（GitHub 背景），推文只谈开源与 AI 代理，没有任何项目、代币或参与入口，属于个人号。）, @dmlsol（该账号的 11 条推文全部是转推，没有 1 条原创；仅用于给主号 @dmlxbt 引流，没有项目官网和预告。）, @Debayomuch（该账号是 NFT 收藏者或散户 KOL，只做第三方抽奖和转发（如 Theoddz、Rough_Ryders），不是项目官方账号。）, @isbaniaz（该账号是 NFT 收藏者或散户玩家（属于 WL 抽奖链），帖子都是帮第三方项目做 GTD 抽奖，不是项目官方账号。）, @CGX0122（该账号是合约散户或中文 KOL，推文主要是空投教程和合约吐槽，不是任何项目的官方账号。）, @Shaq82080（该账号是 Robinhood Chain NFT 社区的活动主持人或传播者，内容是抽奖和喊单，不是项目官方账号。）, @chaddu（该账号是现实世界的室内高尔夫球场 Moontower Golf Club 创始人，业务不属于加密或打新方向。）, @L0STE_（该账号是 Solana 生态个人开发者或 KOL（Superteam ITA），谈论量子抗性进展，不是新项目官方账号，也没有可参与的发行。）, @VivekOnChain（该账号是 Web3 研究或内容型 KOL、AVAX 节点运行者，只输出评论和线程，不是项目官方账号。）, @Leanboysol（该账号的 LeanBoy 已在 pump 发币上线（有 CA，代币已锁仓，并上了 DexScreener），且属于量子签名硬件基础设施，不符合「已发币上线或基础设施」不收录的规则。）, @Treggs6（个人建设者账号，仅评论 Launch to Seed 与代币经济，非项目官方推特，不建卡。）, @amiasmg（QED Investors 合伙人的个人号，讨论金融科技与 AI，并非打新项目官方推特。）, @SaimunSiam03（个人内容创作者账号，持续为 TapeOut 社区发声，并请求重新加入群组，并非其官方推特。）, @StarknetBro（内容为 Starknet 社区的情绪分享和短句配图，没有项目定位和官网，也缺少可参与发行的信息。）, @QEDInvestors（这是全球风投机构的官方推特，发布 fintech 报告与 IPO 观点，不属于打新或发射台项目。）, @bestinslotxyz（该账号是 BRC20/BRC2.0 维护者和 BISDEX 运营方，2019 年创建的老账号，属于已上线基础设施，非极早期可参与项目。）, @StarkMoustache（$STACHE 已于 10 月发币，并可在 Pumpfun 交易（82 天、175 持有者）；因已上线，不再属于未开盘的极早期项目。）, @Bakxys（这是 LayerZero Labs CBO 的个人号，并非项目官方推特，且 ATLAS 已正式上线。）, @Ducatstable（Bitcoin L1 借贷稳定币协议主网已上线运行，属成熟 DeFi，非极早期打新。）, @LayerZero_Labs（LayerZero 官方实体账号，成熟基础设施，仅公告增持 ZRO，非极早期打新。）, @blakecduncan（个人账号，Alchemy 工程师，讨论智能账户等基础设施，无项目首发或参与窗口。）, @sonsofsatoshi0（Bitcoin Ordinals 系列已发行且推文停留在年中，非极早期、无新参与窗口。）, @LoopScale（Solana 信贷协议已上线运行多条金库，属成熟 DeFi，非极早期打新。）, @HalseyHuth（个人账号，PayBox/MoonPay 成员，讨论 x402 等，无项目首发或参与窗口。）, @PayBox（AI 代理钱包产品已在多端上线，粉丝逾 4 万，非极早期打新。）, @kleffew94（个人账号，讨论 agent 接口与 x402，非项目官方号，无打新窗口。）, @caleb_banister（LayerZero 联创个人账号，成熟项目，无打新或参与窗口。）, @arilitan（个人账号，前 LayerZero COO，仅转推与生活内容，无项目打新窗口。）, @omniriskio（这是 AI 加密风险情报分析号，长期发布行情观点贴，但官号从没发过代币、预售、mint 或 whitelist 预告，不是仍可参与的极早期打新标的。）, @itsjujugames（这是拉各斯的独立游戏工作室，主推 VODOU: Hunting Grounds；按规则游戏类不收，且它没有代币、mint 或任何打新安排。）, @baysemarkets（这是已上线的非洲预测市场平台，关注者 2.2 万，属于成熟运营项目，近期内容都是大选盘口推广，没有代币、mint 或早期参与机会。）, @gmsolana_show（这是面向非洲 Solana 生态的新闻媒体号，内容全部是生态数据快讯，没有项目首发，也没有 mint 或代币发行预告，属于媒体号，不收。）
- 404/失效 (2): @https, @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3781)：ufNext=3078, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['挖矿']
