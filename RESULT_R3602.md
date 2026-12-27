# RESULT R3602

- 时间：2026-12-28 07:45 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 143（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 112.136 -> 112.136 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 362 -> 412 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=54 nonNft=51 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=43)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=415, bytes=3002923)

## 新收录 (2 张)

- houdini-ai｜Houdini AI｜@Houdini_Ai｜打新｜focus:false｜links.x=https://x.com/Houdini_Ai｜官号12-10新建、226关注，已发文档并官方预告Houdini Node「Coming soon」，仍属极早期
- minelabcloud｜MINELAB｜@MINELABCLOUD｜挖矿｜focus:false｜links.x=https://x.com/MINELABCLOUD｜官号明确 Coming soon 的浏览器 BTC 云挖矿项目，极早期仍可参与

## 观察 / 拒绝

- watch (3): @xlaunchfun（X Layer发射台已上线且$XLAUNCH已流通，非极早期新机会，留观察看后续新盘）, @valhist（个人KOL号，正预热自有项目(valhistgame)，需转查项目官号后再判断）, @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: DogeOS 生态极早期发射台，testnet 已开放仍可参与，官号活跃预告）
- reject (29): @deepfilip（个人生活/呼吸冥想类账号，与加密打新无关，无项目主体）, @DawnglassOnline（浏览器战术RPG游戏，且$DAWN代币已上线开盘，游戏类按规则不收）, @migo5468（个人NFT玩家/KOL账号，发帖为他人项目推广，非项目官号）, @thelastwalle（Solana多人淘汰生存游戏，devnet测试中，游戏类按规则不收）, @kingxnclaiir（个人NFT交易者/KOL，无自有项目，非官号）, @saltkingdoms（Solana自主策略游戏（开放playtest），游戏类按规则不收）, @Seawin_eth（个人KOL/打新点评号，内容为点评他人mint，非项目官号）, @amiasmg（QED 投资人个人号，非项目官号，无打新线索）, @satflow（已上线运营的 Ordinals 借贷/交易平台，非极早期）, @QEDInvestors（传统 fintech 风投机构官号，非加密打新项目）, @ord_net（已上线运营的 Ordinals 收藏市场，非极早期）, @RogueInfra（已运营的 Zcash 矿池基础设施，非打新项目）, @Bakxys（LayerZero 高管个人号，非项目官号）, @Ordinal_io（已上线运营的 Ordinals 收藏平台，非极早期）, @tracksthedev（已发币 $TRACKS 的 dev 检测工具，非极早期打新）, @LayerZero_Labs（LayerZero 官方号，ZRO 早已发币上线，属成熟项目且无新 mint/预售动作，非极早期。）, @trygamma（Gamma.io 为 2021 年建立的成熟比特币发行平台，产品已上线多年，非极早期。）, @612ceros（BTC/ETH 行情分析 KOL，非项目官方号且无打新动作，属媒体号不收。）, @blakecduncan（Alchemy 工程师个人号，内容为以太坊/账户抽象技术讨论，非项目官号无打新动作。）, @LoopScale（Loopscale 订单簿借贷协议已上线并有真实 TVL 与多资产金库，属成熟 DeFi 老项目。）, @HalseyHuth（个人号（PayBox/Moonpay 成员、天使），以技术与行业观点为主，非新项目官方号。）, @PayBox（AI 钱包基础设施，iOS/安卓/桌面/Web 均已上线，未见预售或 mint，属已上线基础设施非早期打新。）, @kleffew94（个人号，x402 协议合著者，内容为观点/使用分享，无新项目打新线索。）, @caleb_banister（LayerZero 联创个人号，推文多为表情与闲聊，无打新/发行动作。）, @arilitan（前 LayerZero COO 个人号，推文极少且与打新/项目发行无关。）, @extendedapp（前 Revolut 团队创建的 perp DEX 已发币上线：XTEN 已完成空投和回购销毁，不属于极早期，也没有新的 mint 或预售机会。）, @omniriskio（AI 加密风险情报账号，仅发市场观点，无代币发行、mint 或参与入口，且6月起停更，自称跨链未核验。）, @Keji_Giwa（个人号，内容为尼日利亚 Giwa Gardens 水上乐园运营与顾客纠纷，与加密打新无关，仅与 GIWA 名称相同。）, @lifofifo（◉RD(ord.net) 核心成员个人号，所属 Ordinals 市场已长期运营并有实际成交，非极早期新项目官号。）
- 404/失效 (1): @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3603)：ufNext=412, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['GO盘']
