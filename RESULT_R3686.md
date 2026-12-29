# RESULT R3686

- 时间：2026-12-30 03:16 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 139（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 109.677 -> 109.677 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 4, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1445 -> 1495 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=53 nonNft=50 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=39)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=446, bytes=3056032)

## 新收录 (3 张)

- xveil｜XVeil｜@_XVeil｜台子/Meme｜focus:false｜links.x=https://x.com/_XVeil｜X Layer 首个隐私发射台官号，极早期且已上线可参与
- ilumwallet｜ILUM｜@ilumwallet｜打新｜focus:false｜links.x=https://x.com/ilumwallet｜X Layer 后量子钱包/金库官号，极早期且已宣布上线可参与
- okpaddotcash｜OKpad｜@OKpadDotCash｜台子/Meme｜focus:false｜links.x=https://x.com/OKpadDotCash｜官号极早期（tw=1，fol=4）自宣 OKPAD 即将上线 X Layer，为基于 Uniswap v4 与 ML-DSA-65 后量子签名的发射台，尚未开盘仍可参与。

## 观察 / 拒绝

- watch (5): @TheDeep_xyz（Ink 生态早期 DeFi 流动性协议（单币存款、积分累积）尚可参与，但无代币/TGE 或开盘预告，且 4 月起停更。）, @Treggs6（个人KOL，讨论Launch to Seed代币模式，非项目官号且无自身发射预告）, @Sizu_meme（Sui上NFT发射台，testnet已开放但主网未开盘，属台子类可观察）, @luciaprotocol（营销基础设施协议，已启动空投与TGE计划Q1 2027，非极早期新发射）, @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: DogeOS上极早期模块化代币发射台，官号宣布testnet开放且仍可参与，符合发射台收录）
- reject (26): @jessexai_（个人 AI/机器人资讯 KOL，纯观点与新闻搬运，无项目、无官网、无任何 mint/发射预告。）, @GeoApo13（个人号仅为已上线老项目 $PEAQ 站台唱多，非项目官号也无新发行线索。）, @AjayKP0786（10 关注、20 条转推 19 条的路人号，仅转述他人 $OPAN，非项目官号。）, @RodinsRevenge（政治/媒体史与阴谋论长文账号，与加密打新完全无关。）, @ryanxaler（《网上南宁》为已上线的元宇宙游戏，创始人明确表示不发币且正做天使轮融资，属游戏项目。）, @0xCorvusCorax（个人 NFT 艺术家/degens 号，内容是 $INK/$BOOK 行情与第三方发射台点评，非项目官号也无自家发行。）, @clonkapp（Clonk 是 AI Agent 订阅制软件产品，无代币、无 mint/白名单/测试网等加密发行动作，属基础设施/AI 工具。）, @BiaLos（NFT 艺术家个人号，自家集合已 mint 完成，属已上线老项目与个人创作号。）, @AmbitiousTuu（95 关注的路人个人号，仅转述 @GinkoINK Seed 免费 mint 等他人项目，非项目官号。）, @leftclickbuynft（成熟NFT艺术家/收藏平台创始人，非极早期打新项目，无新发射预告）, @SlateAgent（$SLATE已通过Montra在Elysium上线交易，属已发币上线项目）, @amiasmg（QED投资人个人号，非项目官号，无打新内容）, @OnChainGm（多链faucet/桥聚合工具，属基础设施，非极早期打新）, @yourfriendSOMMI（大号KOL/YouTuber，评论行情与PulseChain，非项目官号）, @QEDInvestors（传统VC机构官号，非加密打新项目）, @CrusherHODL（PulseChain 生态 KOL/分析师，非项目官号，无新项目预告）, @Bakxys（LayerZero Labs CBO 个人号，非新项目官号）, @CryptoCoffee369（PulseChain 生态 KOL，非项目官号，无新项目预告）, @LayerZero_Labs（LayerZero Labs 官方号但已成熟上线，非极早期打新）, @Peplord（PulseChain 生态 KOL/内容号，非项目官号）, @LibertySwapFi（PulseChain 已上线 DEX 项目，非极早期）, @blakecduncan（Alchemy 工程师个人号，非项目官号）, @iamphil123（PulseChain 社区个人号，非项目官号）, @LoopScale（Solana 上已成熟运行的订单簿信贷协议，产品上线已久且无新发行，不属于极早期可参与项目。）, @HalseyHuth（个人号（Moonpay/PayBox 成员）以行业观点与转推为主，非项目官方账号。）, @PayBox（AI Agent 钱包产品已上线（iOS/Android/桌面/网页），属已上线基础设施，无代币发行或极早期参与窗口。）
- 404/失效 (1): @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3687)：ufNext=1495, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['台子/Meme']
