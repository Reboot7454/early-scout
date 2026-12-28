# RESULT R3630

- 时间：2026-12-28 21:46 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 152（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 111.48 -> 111.461 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 3, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1762 -> 1812 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=42 nonNft=42 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=52)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=438, bytes=3037714)

## 新收录 (1 张)

- mytier-official｜MYTIER Universe｜@Mytier_official｜挖矿｜focus:false｜links.x=https://x.com/Mytier_official｜官号 12/28 宣布 Testnet 2.0 正式上线，主网未发、手机挖矿仍可直接参与，按挖矿类极早期收录

## 观察 / 拒绝

- watch (1): @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 这是 DogeOS 支持的模块化代币发射台官号，测试网已全面开放，可创建并交易代币，处于极早期且仍可参与。）
- reject (32): @CryptoTony_95（老号KOL，内容为meme喊单与转推，无项目官号预告或可参与打新。）, @distopyian（个人交易者号，反复喊单同一Solana meme，非项目官号且已发币。）, @scexofficial（越南持牌交易所已正式运营并公布牌照，属已上线老项目而非极早期打新。）, @0xdefidaniel（个人交易KOL，内容为吐槽与交易截图，无项目官号预告。）, @GaonaEliza55939（$BSIDE代币已在Ethereum上线并公布合约，属已发币项目，非极早期。）, @HumanBehindArt（官号0推文，无任何预告或可参与信息，无法确认项目进展。）, @ianzinn081（个人NFT/体育博彩KOL，内容为推广他人项目与赛事预测，非项目官号。）, @CrazyMines_（BNB Chain P2E挖矿游戏，按规则游戏类不收。）, @theGeekyMidget（音乐/文化行业个人创始人号，与加密打新无关。）, @perpimons（Solana perp交易游戏化产品，已发$PERPI代币并上线交易，属游戏+已发币，规则排除。）, @miningunivers3（这是挖矿项目的资讯和测评 KOL 号，并非项目官号，也没有自有可参与的新盘。）, @Oringold_（这是只对 CAS20 标准做科普和叙事解读的 MEME KOL，属于纯解读媒体号，不收录。）, @amiasmg（这是 QED Investors 合伙人的个人号，内容为金融科技观点，没有打新元素。）, @ethnimbus（这是老牌以太坊共识客户端基础设施团队，并非打新项目。）, @phi_token（这是 Pi 生态中已运营的挖矿应用，用户已过万并获生态主网徽章，并非极早期新盘。）, @QEDInvestors（这是风投机构官号，发布金融科技行业报告，没有代币或首发动向。）, @Bakxys（这是 LayerZero CBO 的个人号，内容为机构级（ATLAS）公告，属于个人身份和成熟项目。）, @LayerZero_Labs（这是 LayerZero Labs 机构公告号，ZRO 已是成熟上线资产，只有回购公告，没有新发行。）, @blakecduncan（这是 Alchemy 工程师的个人技术号，讨论以太坊与 AI 智能账户，没有打新内容。）, @LoopScale（Solana 上的借贷协议已上线，长期运营，只发布产品更新，没有新开盘或可参与的额度）, @HalseyHuth（个人账号（MoonPay/PayBox 建设者），无项目官方打新信息）, @PayBox（AI Agent 钱包已全面上线（iOS/Android/桌面/Web），属已上线产品，无新开盘）, @kleffew94（个人账号（x402 共同作者）只发观点与点评，无项目官方打新）, @caleb_banister（个人账号（LayerZero Labs 联合创始人）多为调侃性短推，没有项目发售信息）, @arilitan（个人账号（前 LayerZero COO），近两年仅 2 条原创，无项目动态）, @extendedapp（XTEN 已发币并进入回购销毁、空投领取与签署窗口，属于已上线成熟项目）, @omniriskio（加密风险数据的 AI 分析工具，没有代币发行或可参与的额度，属于基础设施和内容账号）, @ryanzarick（个人账号（LayerZero 联合创始人兼 CTO），谈自家技术路线，没有面向公众新开盘）, @SteakhouseFi（Morpho/Base 上成熟机构级金库与资管产品，已长期上线运行，无新盘、预售或早期参与窗口，非极早期打新标的。）, @reservoir_xyz（Agua Global Carry 等金库产品自 8 月上线已运行数月且 TVL 过 2000 万，属已上线收益产品，非极早期可打新项目。）, @MeteoraEco（Solana 上成熟发射台生态官方号，DBC/DAMM 等基础设施持续运营，当前仅为 shipmas 教学活动，非极早期新项目。）, @_itzsammy（个人账号，推文全是政治与时评内容，无任何项目、代币或可参与机会信息。）
- 404/失效 (3): @https, @marygooneratne, @The
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3631)：ufNext=1812, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['挖矿']
