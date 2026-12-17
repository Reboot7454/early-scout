# RESULT R3122

- 时间：2026-12-18 04:29 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 144（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 137.15 -> 136.993 | spendUsdEst≈0.1420
- smartFollow: {"calls": 18, "newHits": 1, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1298 -> 1348 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=49 nonNft=45 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=49)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=431, bytes=2924469)

## 新收录 (1 张)

- sprouttide｜Sprout Tide｜@SproutTide｜打新｜focus:false｜links.x=https://x.com/SproutTide｜极早期官号（tw=1、fwing=0）有独立官网并发布 waitlist 上线预告视频，符合官号预告收录。

## 观察 / 拒绝

- watch (1): @OrdDropz（官网与官号确认其为 Ordinals 发射台，官号可自证，但仍可参与的是上线项目而非打新；官号无自有 mint 或预售预告，且已运营约一年，非极早期，暂列观察。）
- reject (32): @jareddk（Anthropic 联合创始人个人号，非加密打新项目，无任何发行或参与线索。）, @ReemarhRee（NFT 玩家/KOL 个人号，仅转发他人 mint 信息，非项目官号。）, @Hasdot313（社区 mod/域名投资人个人号，仅做抽奖转发，非项目官号。）, @FreshAlpha_（KOL 喊单号，推 pump.fun 已发币 meme，非项目官号。）, @am_kyrian（NFT 玩家个人号，新开小号，无项目发行线索。）, @AgentBotega（AI agent 支付话题讨论号，无代币发行或参与线索。）, @J5jayfive（股票/行情分析个人号，非加密打新项目。）, @StatlyHQ（数据/喊单号，推已发币 meme 与第三方代币，非项目官号。）, @GrantBradford（Robinhood 客服高管个人号，无原创内容，非加密项目。）, @perptools（DEXTools 旗下永续合约 DEX，Season 2 交易积分已在运营，产品已上线多时，非极早期打新；且已接入 LayerZero Atlas，属运营中平台。）, @Divert_Security（网络安全反侦察公司号，刚开放 Defender Vault 免费 IP 情报源，属基础设施/安全产品，无代币发行或可参与的早期额度。）, @HypedLaunches（Hyperliquid NFT  marketplace/发射台已运营多年，156 个系列已收录、429 个 NFT 已铸造，属成熟平台而非极早期可参与项目。）, @crypto_ninjas（纯新闻解读与行情分析媒体号，无自有项目、无发行行为，属媒体/KOL，按规则不收。）, @LayerZero_Labs（LayerZero Labs 公司财库公告号，内容为增持 ZRO 与免责声明，既非新发行也无参与入口，不建卡。）, @EverValueCoin（$EVA 已上市运行，每日发布 Burn Vault 数据与巴拉圭矿场视频，EVA Market/Locker 均已上线，非极早期项目。）, @DogiDrc20（DOGI 为 2023 年 3 月首个 DRC-20 代币，现有 11,000+ 持有者与 DAO 治理，属已上线老项目，不符合极早期门槛。）, @caleb_banister（LayerZero Labs 联合创始人个人账号，内容为零散闲聊，非项目官号，按规则个人号不收。）, @arilitan（前 LayerZero COO 个人账号，推文为投资感慨与段子，与项目发行无关，个人号不收。）, @amiasmg（QED Investors 合伙人个人号，内容为 fintech 投资观点与访谈，与加密打新无关，个人号不收。）, @QEDInvestors（这是老牌 fintech 风投机构的官方账号，没有代币或打新预告，不属于极早期项目。）, @Dog_Planet_ERC（Dog Planet 是 2021 年的老项目，DP/DPC/DPS 代币与 DOGEVerse NFT 均已流通，且带游戏属性，不是极早期项目。）, @Bakxys（这是 LayerZero Labs CBO 的个人账号，并非项目官方账号，而且 ATLAS 已上线，没有打新线索。）, @blakecduncan（这是 Alchemy 工程师个人账号，只讨论 post-quantum 与 bundler 技术，没有项目发行线索。）, @LoopScale（这是成熟的 Solana 链上订单簿借贷协议，产品和金库长期运行，并非极早期打新。）, @HalseyHuth（这是 PayBox/Moonpay 团队成员的个人账号，内容多为个人观点以及对生态项目的第三方推荐。）, @PayBox（PayBox 的 AI Agent 安全钱包已在 iOS、Android、桌面端上线，不是打新项目或处于发射期的项目，也没有参与窗口。）, @ApyPulsePro（这是自动发帖的 DeFi 收益率与 TVL 数据内容账号，无项目发行、代币或参与入口。）, @omniriskio（这是风险分析内容账号，官方账号只发市场评论式短句，没有官网、也没有早期参与入口或上线预告。）, @ryanzarick（这是 LayerZero Labs 联合创始人兼 CTO 的个人账号，ATLAS 与 Zero 均已上线，并非早期打新。）, @SteakhouseFi（Steakhouse 是服务机构的 DeFi 金库管理方（Morpho、Kamino 上的策展），已上线，成熟，无代币发行、无 mint、无打新机会，属于老项目。）, @reservoir_xyz（Reservoir 是已上线的收益金库产品（Agua Global Carry 等，TVL 已超 2000 万），属于老项目；无代币发行、无 mint、无参与门槛，不符合打新条件。）, @DocumentingPRL（该账号是记录 PEARL、Pearl Research Labs 数据的第三方日更记录号，不是项目官号；且 Pearl 网络已运行到第 33 周，PEARL 已产出 4.08 亿枚，属于已上线挖矿项目，不属于极早期打新。）
- 404/失效 (1): @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3123)：ufNext=1348, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['GO盘']
