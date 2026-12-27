# RESULT R3566

- 时间：2026-12-27 13:45 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 145（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 64）
- GetXAPI: balance_total 113.018 -> 113.009 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 3, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1679 -> 1729 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=29 nonNft=29 | keywordSentToDs=22 | nonKwSentToDs=10 (probed=47)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=2 | dsFallback=false
- docsSynced: true (candidates=400, bytes=2976497)

## 新收录 (1 张)

- unixlayer｜UNIX｜@unixlayer｜台子/Meme｜focus:false｜links.x=https://x.com/unixlayer｜XLayer 上 Uniswap v4 hook 发射台官方号（7 推、33 粉、0 天新号），首币 $UNIX 开盘首日、仍可参与发币，属极早期发射台收录。

## 观察 / 拒绝

- watch (1): @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: DogeOS 生态官方代币发射台，测试网已全面开放可创建并交易代币，极早期且仍可参与。）
- reject (30): @catcursormeme（Solana pump.fun 代币已上线并上架 dexscreener，属已发币上线，按规则不收。）, @therealturch（Stripe 员工个人号，非项目官方推特，无打新机会。）, @JayaGup10（Foundation Capital 投资人个人号，AI 话题，非项目方官号。）, @Demosthenes555（创始人个人号，仅为其项目及他人 WL 抽奖吆喝，非新项目官号。）, @its_pickletime（博彩直播/切片 KOL 个人号，无打新项目。）, @ultrapara（$SIPHON 已在 Hookit/Ink 发币上线并公布 CA，属已发币上线，不收。）, @FabriqTrade（Solana LP 自动化工具已上线迭代，属基础设施/成品，非新发打新。）, @playlootmine（Base 上 2.5D 挖矿 RPG 游戏，属游戏类，按规则不收。）, @BaseChain（链上/铭文艺术收藏个人号，与 Base 无关，属老项目/艺术家，不收。）, @playheistcity（浏览器开放世界游戏且 $HEIST 已上线，属游戏类，按规则不收。）, @LayerZero_Labs（LayerZero 官方号但项目已成熟、ZRO 早已发币上线，仅公告回购，无新打新机会。）, @PayBox（AI Agent 钱包产品已上线 iOS/Android/桌面/网页多端，无打新或白名单动作，属已上线基础设施。）, @LoopScale（Solana 链上订单簿借贷/信用市场已长期运营有稳定 TVL，非极早期打新项目。）, @miningunivers3（手机挖矿项目测评/资讯 KOL 号，非项目官方账号，不予收录。）, @amiasmg（QED Investors 合伙人个人账号，非项目官方号，无打新动作。）, @QEDInvestors（QED 风投机构官方号，发布行业报告与观点，非打新项目。）, @Bakxys（LayerZero Labs CBO 个人号，且 ATLAS 已正式上线，非极早期打新。）, @blakecduncan（Alchemy 工程师个人号，讨论智能账户与以太坊升级，非项目官号无打新。）, @HalseyHuth（Moonpay/PayBox 成员个人号，内容为 x402 与 AI 观点，非独立打新项目。）, @kleffew94（个人账号（x402 合著者、前 Coinbase/Replit），非项目官号，无新项目官方预告或可参与打新入口。）, @caleb_banister（LayerZero 联合创始人个人号，非项目官号，推文为短句闲聊，无新项目预告。）, @arilitan（LayerZero 前 COO 的个人号，自称保姆遛狗，内容与打新无关。）, @omniriskio（AI 链上风险/巨鲸监测分析工具，属数据基础设施类，无代币发射或参与入口。）, @ryanzarick（LayerZero 联合创始人兼 CTO 个人号，内容为既有项目 Zero/ATLAS 路线图，非新项目官号。）, @SteakhouseFi（已上线运营多年的机构级 DeFi 金库/信贷顾问，属老项目，非极早期可参与打新。）, @reservoir_xyz（金库收益产品已上线（Agua 金库运行 4 个月、TVL 2000 万美元），非极早期，仍无新发行。）, @0xLuciferian（Kaspa 社区 KOL/个人号，内容围绕已成熟项目 Kaspa 及社区募资，非新项目官号。）, @MeteoraEco（Meteora 生态营销号，所属协议及 launchpad 已成熟上线，非新建卡片级别的极早期项目。）, @Avimanyutwt（个人号（自称 stealth 构建），无项目官号定位，推文为链接、求职与读书分享，无可参与打新信息。）, @DongBnb（自我定位为 meme 币交易者的个人 KOL 号，非项目官方号，无新资产或发射台可参与，仅行情闲聊，不收。）
- 404/失效 (1): @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3567)：ufNext=1729, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['台子/Meme']
