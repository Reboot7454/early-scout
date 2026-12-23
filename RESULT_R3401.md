# RESULT R3401

- 时间：2026-12-24 00:12 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 156（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 64）
- GetXAPI: balance_total 115.803 -> 115.802 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2780 -> 2830 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=64 nonNft=63 | keywordSentToDs=22 | nonKwSentToDs=10 (probed=58)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; flash(thinking=True) empty/unparsed (finish=stop) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=2 | dsFallback=false
- docsSynced: true (candidates=382, bytes=2918412)

## 新收录 (3 张)

- vectdotfun｜VECT｜@vectdotfun｜台子/Meme｜focus:false｜links.x=https://x.com/vectdotfun｜极早期官号（tw=15、fwing=5），官号明确预告 Coming soon 并已上线 X Layer 后量子发射台，仍可参与
- mindonink｜Mind｜@MindOnINK｜打新｜focus:false｜links.x=https://x.com/MindOnINK｜极早期官号（tw=49、fwing=5），官号发布 MIND 在 Ink 链 mint 预告并已开 mint，仍可参与
- colliedotfamily｜Collie｜@colliedotfamily｜打新｜focus:false｜links.x=https://x.com/colliedotfamily｜极早期官号（tw=3、fwing=3），官号明确预告 coming soon 并发布 sneak peek，DeFi 收益项目仍可参与

## 观察 / 拒绝

- watch (1): @supplycontrol（极早期官号（tw=2、fwing=5）但仅发布招聘信息，无 mint/发射预告，暂列观察）
- reject (28): @rybinfx（系统艺术家个人号，非项目官号，无代币/发射预告）, @KazzYuzaNFT（个人交易/KOL 号，分享打新收益与玩法，非项目官号）, @Bheem_Lounge（交易信号/VIP 社群号，非打新项目官号）, @auni_io（官号零推文、无任何预告或项目信息，无法确认极早期可参与）, @pilldotdev（AI agent 编排工具，属基础设施，非打新/发射项目）, @AntiHerdtrader（个人交易 KOL 号，仅一条推文推广自有交易 App 代币，非极早期项目官号）, @DAMM_Capital（量化DeFi资管机构，已上线Morpho/Arbitrum，非极早期打新项目）, @Auto_Router（AI模型路由工具，基础设施类，非打新）, @Testnetly（测试网聚合媒体/工具号，非项目方打新）, @ZKGraph（已上线Solana/Starknet并锁仓代币，非极早期）, @PuffLaunchpad（$PUFF已正式上线Solana并发币，非极早期）, @DenariaFinance（Arbitrum永续合约平台，已上线运营，非极早期）, @Peplord（PulseChain行情KOL/媒体号，非项目方）, @heypcbai（AI PCB设计工具，基础设施类，非打新）, @CrusherHODL（PulseChain链上分析KOL，非项目方）, @elysiumcityio（$ECITY已上线Robinhood Chain并发币，非极早期）, @OndoPerps（Ondo 旗下永续合约产品，已上线运营，非极早期打新。）, @dr_pegger（PulseChain 分析 KOL，个人观点号，非项目官号。）, @ProprXYZ（已运营的 prop firm 平台，有营收与付费用户，非极早期。）, @VexicanHexican（PulseChain/HEX 社区个人号，非项目官号。）, @DeFiTriggs（PulseChain 社区个人号，非项目官号。）, @yourfriendSOMMI（加密行情 KOL，个人观点号，非项目官号。）, @starkfiapp（Starknet 上已发布的 DeFi CLI 工具，非打新项目。）, @SOCKETProtocol（成熟跨链基础设施协议，非极早期。）, @mayan（成熟跨链桥协议，非极早期。）, @TacBuild（已上线公链，且发生桥安全事件，非极早期打新。）, @KaspaDollar（Kaspa 生态稳定币项目，官号仅1条原创且为10月旧公告，无新预告或可参与入口，属基础设施非打新。）, @safetrade（2019年成立的老牌交易所，内容为上线公告与运维通知，非极早期项目。）
- 404/失效 (2): @particxle, @asaef
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3402)：ufNext=2830, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['台子/Meme']
