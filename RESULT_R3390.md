# RESULT R3390

- 时间：2026-12-23 18:42 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 135（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 115.969 -> 115.967 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 1, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2230 -> 2280 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=66 nonNft=64 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=37)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=366, bytes=2892818)

## 新收录 (4 张)

- feesablehq｜Feesable｜@feesablehq｜台子/Meme｜focus:false｜links.x=https://x.com/feesablehq｜Solana 可编程发射台官号 2026-12-21 新建、fwing=2，程序已部署并可参与，按「台子」收录。
- pinetswap｜PinetSwap｜@PinetSwap｜台子/Meme｜focus:false｜links.x=https://x.com/PinetSwap｜SidraChain 上的 DEX 官号已明确预告 Launchpad 即将/2027 上线，按新收录门槛（官号自预告即收）收录为台子。
- ethchysolana｜Ethchy｜@ethchysolana｜台子/Meme｜focus:false｜links.x=https://x.com/ethchysolana｜项目官号 12-23 自宣开放 Ethchy，即 Solana 上的以太坊符文发射台，以 ETH 计价；该账号账号极新且仍可参与，满足「官方推特 + 极早期仍可参与」的新收录门槛。
- mintcraftsol｜MintCraft.io｜@MintCraftSol｜台子/Meme｜focus:false｜links.x=https://x.com/MintCraftSol｜Solana 上的 AI 代币发射台项目官号，fol=55、fwing=5，属于极早期，且发射台立即可以部署参与，按发射台收录门槛归入「台子/Meme」。

## 观察 / 拒绝

- watch (4): @Qavvixyz（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 账号 2026-10 新建、仅 44 推 8 关注者，12-23 刚推出 Solana 后量子 Launchpad 且当前仍可参与（零发行费），按极早期发射台收录。）, @ZKGraph（命中基础设施/Marketplace 规则兜底转 watch | DS原判: Solana+Starknet 跨链发币协议，官号仅 11 条推、fwing=92，极早期且可直接参与发起代币，按台子收录。）, @Testnetly（该账号只是测试网和空投指南的聚合号，只转介他人测试网，项目官号没有自有项目发行或开盘预告，暂列观察。）, @HypedLaunches（Hyperliquid NFT 市场与行情数据账号处于运营状态，近期仅发布每日数据播报，项目官号没有自有新发行或参与窗口，暂列观察。）
- reject (26): @karshtrades（个人交易KOL账号，只点评 pumpfun 机制与晒收益，无自有项目或任何 mint/预售预告。）, @0xGramps_eth（个人号，内容为 gm 日常与转推他人 NFT mint，没有自有项目官宣。）, @pixonme_（个人内容创作者/社群 CM，发行业八卦与个人动态，无项目方发行信息。）, @AzzleAI（Base 上的 AI Agent 结算基础设施，代币已在链上流通并单小时 +670%，属已发币上线项目，非极早期可参与。）, @dupsyofficial（第三方 NFT 打新日历式搬运账号（每日多链 mint 汇总），非项目官号，不建卡。）, @Fxmoontrading（外汇/黄金交易信号频道，与加密打新完全无关。）, @cocoedasf_（个人生活/内容创作者账号，推文为日常闲聊，无任何项目或发行信息。）, @Machiz（Lightspeed 风投 CMO 个人号，谈 VC 官网/投资观点，非项目方也非打新标的。）, @PlayAstrocade（AI 游戏创作平台，产品已上线运营（游戏均可直接玩、创作者已有播放量），属游戏赛道，不收录。）, @amiasmg（QED Investors 投资人的个人号，只讨论金融科技，并非项目官号，没有打新参与点。）, @Uni_Hexa（已上线运行的 BTC 原生资产现货市场（BRC-20/Runes），无新打新或挖矿参与窗口，属于已上线基础设施。）, @repponet（代币已在 Base 上线并持续回购销毁，推理产品已公开发布，属于已发币上线项目而非早期打新。）, @halmoslabs（这是用 AI 自动化开展生物医学科研的基础设施（YC F26），不是加密打新，没有可参与窗口。）, @QEDInvestors（这是老牌金融科技风投机构官号，不是项目，无打新或挖矿机会。）, @mamo（已上线的消费级股票组合管理应用（Base 上代币化股票），非打新或挖矿项目。）, @Peplord（这是 PulseChain 个人 KOL 与分析号（内容围绕 PulseTickers），非项目官号，无打新机会。）, @blankbio_（YC 生物科技公司项目官号，自称 RNA 基础模型；该账号没有代币、mint、空投或任何可参与的加密发行点。）, @Bakxys（这是 LayerZero CBO 的个人号，内容是公司动态评论，既非项目官方发行号，也不属于打新或发行活动。）, @CrusherHODL（该账号是 PulseChain、HEX 生态的个人分析型 KOL，推文为代币清单与长文观点，没有自有项目发行。）, @openhagenai（该账号只有论文解读串推，账号资料（bio）仅有短链，没有官网、产品或发行预告，无法确认属于可参与的打新标的。）, @LayerZero_Labs（虽然这是 LayerZero 项目官号，但 ZRO 早已发行并上线，属于成熟老项目，而且没有新的发行或参与窗口。）, @dr_pegger（这是 PulseChain 的个人宏观分析师账号，内容为生态观点和链上事件评论，没有自有项目发行。）, @ethy_agent（AI交易终端已上线V3并做五折促销，属成熟产品非极早期可参与打新。）, @VexicanHexican（PulseChain/HEX社区个人KOL号，无项目方打新或预售动作。）, @blakecduncan（Alchemy区块链基建开发者个人号，属基础设施个人号不收。）, @HI_0001_（已公布CA发币且内容为研究长文，属已上线项目非极早期可参与。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3391)：ufNext=2280, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['挖矿']
