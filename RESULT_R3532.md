# RESULT R3532

- 时间：2026-12-26 20:46 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 136（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 113.795 -> 113.79 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 3, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 3096 -> 29 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=49 nonNft=48 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=36)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=424, bytes=3008252)

## 新收录 (8 张)

- pqfuture｜PQ Future｜@PQFuture｜台子/Meme｜focus:false｜links.x=https://x.com/PQFuture｜X Layer 上后量子签名（ML-DSA-65）代币发射台官号，tw=4 极早期，PQSBT 灵魂绑定代币现可领取，官方公布合约，仍可参与。
- helpsomebodypad｜Help Somebody Pad｜@HelpSomebodyPad｜台子/Meme｜focus:false｜links.x=https://x.com/HelpSomebodyPad｜极早期Solana发射台，官号已宣布launches live且仍可参与，符合发射台收录条件。
- tradeontrench｜Trench Dex｜@TradeOnTrench｜台子/Meme｜focus:false｜links.x=https://x.com/TradeOnTrench｜PulseChain多链发射台，官号宣布Trench Bot coming soon及V3 Launchpad，仍可参与，符合发射台收录。
- nordlaunchapp｜NORD｜@NordLaunchapp｜台子/Meme｜focus:false｜links.x=https://x.com/NordLaunchapp｜Base公平发射台，官号确认12/26 18:00 UTC开盘首个代币NORD，极早期仍可参与，符合发射台收录。
- tickreef｜TickReef｜@TickReef｜挖矿｜focus:false｜links.x=https://x.com/TickReef｜极早期官号（tw=9）已开放白名单申请，HIP-4 做市机器人仍可参与，符合收录门槛。
- andtrinxtasks｜Andtrinx｜@Andtrinxtasks｜台子/Meme｜focus:false｜links.x=https://x.com/Andtrinxtasks｜极早期官号（tw=12）发布 AI agent 可验证工作层预告，Robinhood Chain 上 Coming soon，仍可参与。
- lathenxyz｜Lathen｜@lathenxyz｜台子/Meme｜focus:false｜links.x=https://x.com/lathenxyz｜极早期官号（tw=3）发布 Solana 大单执行台预告并已上线，仍处早期可参与。
- sworlapp｜Sworl｜@sworlapp｜台子/Meme｜focus:false｜links.x=https://x.com/sworlapp｜极早期官号（tw=4）发布 Solana 代币化股票撮合引擎并已上线，仍处早期可参与。

## 观察 / 拒绝

- watch (4): @AI2HumanLabs（AI代理任务市场/验证层，属基础设施类，非打新发射台，暂列观察。）, @coldseal_xyz（Solana密封订单永续DEX，devnet阶段，属衍生品基础设施非打新，列观察。）, @IKNOxyz（永续合约市场数据聚合工具，Private Beta 12/28开放，属数据基础设施非打新，列观察。）, @ZKoreHQ（BNB 链 ZK 隐私层，PrivacyNote 已上主网但暂无代币/mint/白名单入口，暂列观察。）
- reject (22): @ArthurConmy（Anthropic 研究员个人号，只谈模型对齐与安全，非加密打新项目官号。）, @BryceWeiner（个人号，还在售的 Solana 代币（…pump）已上线交易，属于已发币，且是个人交易机器人展示，并非官方新发。）, @x039panda（NFT 抽奖/推广号，推特几乎全是替其他项目发 WL/GTD 抽奖，非项目方官号也无自身发行预告。）, @zhuifei008（中文现货/链上交易 KOL 个人号，发打狗频道与返佣邀请码，非项目官号。）, @liamihorne（Optimism 联创、现 build @tempo 的个人号，谈及行业随笔与产品演示，未发布具体可参与的早期发行。）, @Sanity（Freenet 创始人个人号，去中心化网络项目，非代币打新发行。）, @UnderDogXmm（中文叙事号/KOL，偶尔自开 meme 盘但只发故事与蹭热点，无正式官号发行预告可参与。）, @0xPerth_（个人生活/交易日常号，为 @fomo 员工随口发推，未发布可参与的新发行。）, @AdamKnees（Snowflake 数据基础设施从业者个人号，AI 播客内容，与加密打新无关。）, @Yieldy_io（稳定币收益聚合产品，已开放早期名单，属DeFi收益工具而非打新/发射台，且非极早期可参与新盘。）, @lakzonevn（NFT空投/Alpha信息聚合KOL号，非项目官号，不收。）, @amiasmg（QED Investors合伙人个人号，非项目官号，不收。）, @QEDInvestors（传统VC机构官号，非打新项目，不收。）, @Bakxys（LayerZero Labs CBO 个人号，非项目官号，且 ATLAS 已上线。）, @dexdoai（AI 推理市场已上线并有交易量，属已发币上线项目，非极早期打新。）, @tenoninfra（支付基础设施公司，非打新项目，且已与 GMGN 等合作运营。）, @LayerZero_Labs（LayerZero Labs 官方号，已发币 ZRO，老项目，非极早期。）, @ThalerFinance（SOL 收益产品已运行主网 private beta 并公开 Q1 2027，属已上线收益产品，非打新。）, @myrenfinance（Ren 已在 Tempo 上线支付产品，属已上线项目，非极早期打新。）, @blakecduncan（Alchemy 员工个人开发者号，只谈 AI 智能账户与以太坊升级，非项目官号也无 mint/预告。）, @MynerBtcMine（代币已在 Solana/Raydium 上线流通，靠回购话术和 2027 上市画饼，非早期未开盘项目。）, @MKIAnTT（Solana 开发 IDE/形式化验证工具，属基础设施开发者工具，无代币或 mint 参与入口。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3533)：ufNext=29, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['GO盘']
