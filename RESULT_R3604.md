# RESULT R3604

- 时间：2026-12-28 08:45 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 142（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 112.117 -> 112.113 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 462 -> 512 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=57 nonNft=54 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=42)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: flash(thinking=True) err (The read operation timed out) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=420, bytes=3009564)

## 新收录 (5 张)

- xlaunchfun｜XLaunch｜@xlaunchfun｜台子/Meme｜focus:false｜links.x=https://x.com/xlaunchfun｜X Layer 上极早期发射台，官号活跃且 2.0 已上线仍可参与
- solanaperc｜Perc｜@SolanaPerc｜打新｜focus:false｜links.x=https://x.com/SolanaPerc｜Solana 上极早期永续市场协议，官号活跃且市场发射已上线可参与
- floory-eth｜Floorpadeth｜@Floory_eth｜台子/Meme｜focus:false｜links.x=https://x.com/Floory_eth｜以太坊极早期发射台，官号活跃且代币发射可参与
- xroutertech｜X Router｜@Xroutertech｜台子/Meme｜focus:false｜links.x=https://x.com/Xroutertech｜X Layer 上 AI Agent 代币发射台官方号极早期（仅 7 推、关注 9、12-28 新建），仍可参与发射。
- rushedfun｜Rushed｜@rushedfun｜台子/Meme｜focus:false｜links.x=https://x.com/rushedfun｜基于 @SatRush 的 X 账号挖矿发射台，官号 12-28 新建、仅 13 推，机制极早期仍在推进。

## 观察 / 拒绝

- watch (1): @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: DogeOS背书的模块化代币发射台，testnet已全面开放可创建并交易代币，极早期仍可参与。）
- reject (28): @migo5468（个人NFT玩家/KOL号，无项目官号或可参与打新动作）, @thelastwalle（Solana 多人生存游戏，属游戏类硬排除）, @kingxnclaiir（个人KOL/社区管理员号，非项目官号）, @saltkingdoms（Solana 全链策略游戏，游戏类硬排除）, @valhist（个人KOL/研究员号，非项目官号）, @Seawin_eth（个人KOL号，内容为他人项目点评，非项目官号）, @BaseBario（Base 生态游戏/内容项目，游戏类硬排除）, @RogueInfra（已上线的Zcash矿池服务，属挖矿基础设施，无代币发售或打新窗口。）, @orbiodotso（端到端加密的私人AI聊天/API服务，无代币或打新机制，属基础设施。）, @amiasmg（QED合伙人个人号，内容为金融科技与AI投资观点，与打新无关。）, @satflow（2023年起运营的成熟Ordinals交易市场，非极早期、无待参与打新窗口。）, @QEDInvestors（金融科技风投机构官方号，只发行业报告与观点，无打新项目。）, @ord_net（已上线的Ordinals全链上聚合收藏平台，非极早期、无新发售。）, @Bakxys（LayerZero Labs 高管个人号，非项目方打新账号，且提及产品均已上线。）, @Ordinal_io（2023年成立的Ordinals收藏平台，已成熟且近月停更，非极早期打新。）, @tracksthedev（$TRACKS代币已发币上线交易，产品为dev检查工具，已过打新参与阶段。）, @MoonCoinMemefun（$MOON 已在 Robinhood Chain 公平发射上线并空投，属已发币上线社区 memecoin，非新 mint/早期可参与窗口。）, @LayerZero_Labs（LayerZero 官方成熟大项目，非极早期可参与打新，仅有 2 条公告。）, @trygamma（Gamma.io 为 2021 年起成熟比特币创作者平台，关注 4.4 万，非极早期。）, @612ceros（行情/新闻类 BTC 分析 KOL 号，个人非项目官号，非打新目标。）, @blakecduncan（个人开发者（Alchemy 工程师），属个人号与基础设施讨论，非打新项目。）, @LoopScale（Loopscale 为成熟链上借贷协议（3.6 万关注），非极早期新项目。）, @HalseyHuth（0xHalsey 为个人号（Moonpay/Paybox 员工），非项目官方发行账号。）, @PayBox（PayBox 为已上线成熟产品（iOS/Android/Web 均可用，4.5 万关注），非极早期打新。）, @kleffew94（个人KOL/投资人账号（x402 合著者），非项目官号，无新发射或可参与额度动作，属个人号不收。）, @caleb_banister（LayerZero 联合创始人个人号，仅发短句/表情，且 LayerZero 早已是成熟项目，非极早期。）, @arilitan（前 LayerZero COO 个人号，仅转推与闲聊，无项目官号或极早期发射信息。）, @extendedapp（已上线且已发币（XTEN）的 perp DEX，正处于空投/回购销毁阶段，属已发币老项目，不收。）
- 404/失效 (1): @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3605)：ufNext=512, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['打新']
