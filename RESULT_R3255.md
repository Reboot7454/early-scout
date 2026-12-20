# RESULT R3255

- 时间：2026-12-20 22:59 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 124（SmartFollow 17、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 4、五核心栏 KW 3、Mentions 3 + 候选复核 64）
- GetXAPI: balance_total 124.763 -> 124.623 | spendUsdEst≈0.1220
- smartFollow: {"calls": 17, "newHits": 2, "errors": 1}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1714 -> 1764 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": false, "DogeEVM": false, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": false, "kwCore_CAS20": false, "kwCore_GO盘": false, "kwCore_Elysium": true}
- keywordPromoted=56 nonNft=48 | keywordSentToDs=24 | nonKwSentToDs=8 (probed=50)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=2 | dsFallback=false
- docsSynced: true (candidates=402, bytes=2932295)

## 新收录 (2 张)

- thesumerianseth｜The Sumerians｜@thesumerianseth｜打新｜focus:false｜links.x=https://x.com/thesumerianseth｜官号明确公告 12-21 13:00 UTC 在 Robinhood 链 OpenSea 首发 869 枚 NFT 且仍在收集社区钱包，极早期仍可参与，予以收录。
- privora-xyz｜Privora｜@privora_xyz｜打新｜focus:false｜links.x=https://x.com/privora_xyz｜Solana ZK永续交易所官号，devnet可参与，极早期

## 观察 / 拒绝

- watch (2): @kraktdotfun（Ink 链无许可发射台，属可用产品，但 $KRAKT 已发币并在 DEX/CoinGecko 交易、回购销毁已上线，主代币已过极早期，先观察后续新开盘。）, @bunkronstark（Starknet 生态极早期社交平台官号(6天/49粉)，自建钱包与 BUNKR 锁仓已上线，但无明确 mint/预售窗口，列观察。）
- reject (28): @CPFClondonft（个人 NFT 收藏/互推号，内容为 #Ape #DOG 打气与行情，非项目官号。）, @gmi_fun（Solana 抽卡游戏项目，官号 0 推文、无任何铸造或预告信息，游戏类按规则不收。）, @0xd17（个人 KOL/抽奖转发号，替 @thesumerianseth 做抽奖，非项目官号。）, @jlcjak（个人硬件工程师号，开源摄像头/Backplane 硬件演示，非打新项目。）, @Ugbuericsam（个人研究员/KOL 号，写宏观与前沿市场通讯，无项目或铸造动作。）, @ultimateoba1（近乎空号，仅两条转发他人推文，无 bio、无项目定位与任何预告。）, @0xnirel（永续合约 DEX（perp.city）创始人个人号，perp 类按规则排除，且未公布任何铸造或参与窗口。）, @instarbuilds（AI 机器人硬件项目，官号只发构建日志与公开日记，无代币、铸造或参与预告，硬件/基础设施类不收。）, @LuckyEllyClub（2022年老NFT项目，mint已LIVE且为常规免费mint，非极早期新盘。）, @MARASlipstream（MARA官方基础设施服务，非打新项目，且官号几乎只转推。）, @0xmryan（个人号，SpoutFi已上线beta，非极早期新盘。）, @Forma_Robotics（机器人RaaS基础设施项目，非打新，且近期停滞。）, @KasGateHQ（Kaspa支付基础设施，Mainnet Beta已上线，非打新标的。）, @Kvothe_Web3（个人号，Rattlesnake为Solana客户端研究，非打新项目。）, @AdamWeitsman（知名收藏家个人号，NFT赠送活动，非项目方。）, @freedom_browser（去中心化浏览器基础设施，已融资并TestFlight公测，非打新。）, @icchaxyz（资本市场意图基础设施，private beta，非打新标的。）, @mlunghi2000（Liquid Labs创始人个人号，agent交易产品，非极早期打新。）, @OxSimpleFarmer（个人KOL号，非项目官号，无新项目打新信息）, @Sei（非加密相关账号，无原创内容）, @RenaudDUBOIS10（个人号，讨论密码学与共识，非项目官号）, @MrBlack4384（个人艺术家号，NFT二级市场讨论，非新项目）, @Marcello_AI（个人号，AI研究讨论，非项目官号）, @Transformer_gg（网红营销平台，非打新/发射台，内容为增长教程）, @CminerB0x（个人空投猎人号，非项目官号）, @CambrianNetwork（a16z/Polychain背书的数据基础设施，API已上线，非极早期打新）, @baltexio（跨链隐私兑换服务，已上线运营，非极早期打新）, @AnubisLayer1（Anubis Chain 主网2026年4月已上线，推文为品牌宣传与科普，属已上线老项目，无打新参与入口。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3256)：ufNext=1764, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['挖矿']
