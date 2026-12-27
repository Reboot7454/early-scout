# RESULT R3599

- 时间：2026-12-28 06:15 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 144（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 112.228 -> 112.219 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 212 -> 262 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=45 nonNft=43 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=44)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: flash(thinking=True) empty/unparsed (finish=stop) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=410, bytes=2996309)

## 新收录 (2 张)

- sizedotfun｜Size｜@sizedotfun｜台子/Meme｜focus:false｜links.x=https://x.com/sizedotfun｜X Layer 上的极早期发射台，官号仍高频迭代并开放任意代币配对发币，属早期发射台收录。
- elysiumwallet｜Elysium Wallet｜@ElysiumWallet｜Elysium 生态｜focus:false｜links.x=https://x.com/ElysiumWallet｜25 粉/24 推的极早期官号，自建 Elysium 浏览器非托管钱包，官号亲发 $EWALLET 上线与 CA，仍可参与。

## 观察 / 拒绝

- watch (1): @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: DogeOS 生态极早期发射台，官号已宣布测试网全面开放、可创建的代币并交易，仍可参与。）
- reject (31): @Toonzy（无任何官号原创内容，仅转推，无项目定位与预告，无法确认是项目官号。）, @deepfilip（个人号，内容为哲学/音乐/生活随笔，非项目官号。）, @DawnglassOnline（游戏项目且代币已正式上线并开交易，属已发币上线项目，不在极早期收录范围。）, @migo5468（个人KOL号，内容为NFT收藏与社区互动，非项目官号。）, @stepsolex（Move-to-earn应用已上线Android并开放注册，属已上线产品/游戏类，非极早期打新。）, @thelastwalle（游戏项目（Solana devnet测试），游戏类按规则不收。）, @kingxnclaiir（个人KOL/CM号，内容为NFT与社区闲聊，非项目官号。）, @hashlandsfun（$LANDS代币已发布并给出合约地址，属已发币上线项目，非极早期。）, @Rhoneus（个人号，内容为政治/生活/市场吐槽，非项目官号。）, @kaizen_cap（个人研究/观点号，内容为市场与AI股票评论，非项目官号。）, @lasercatgg（已上线运营的 Solana 狙击/跟单机器人工具，无打新或代币参与入口，属基础设施类。）, @hypurrworld（Hyperliquid 生态 3D 社交游戏世界，非打新项目，按规则游戏不收。）, @satflow（已是成规模的 Ordinals 借贷与交易市场（2.7 万粉、2023 年至今），属老项目上线态。）, @xbyt_org（$XBYT 已发币上线的小型发币/交易机器人号，时间线多为自动行情推送，非极早期可参与机会。）, @Hyperliquid_ES（Hyperliquid 西班牙语社区翻译/资讯号，非项目官方，不收。）, @extendedapp（XTEN 已发币上线并进入回购销毁阶段，空投签署窗口临近截止，属已上线项目非极早期。）, @ord_net（已运营的 Ordinals 全链上收藏聚合市场（荷兰式拍卖、画廊已上线），非极早期打新。）, @entropyIO（Hyperliquid 生态 pre-IPO 永续合约平台，已完成 $14M 融资并上线多市场，属 perp 平台硬排除。）, @Ordinal_io（2023 年起运营的比特币 Ordinals 老牌交易市场，日更成交/挂单晒帖，非极早期，非仍可参与的新盘。）, @trygamma（2021 年起、4.4 万粉的比特币 NFT 发射台/市场，属成熟老项目，近期无新盘窗口。）, @Outcomexyz（HIP-4 预测市场已上线且做到 Season 2、200 万美元奖励，2.9 万粉，属已上线成熟项目。）, @612ceros（交易所联盟 KOL/资讯搬运号，只发 BTC/ETH 行情与 ETF 快讯，不是项目方。）, @Borsa_HL（Hyperliquid 前端终端已运行 24 周积分分发并降费促销，属成熟产品，非极早期。）, @asxn_r（数字资产研究机构与验证者，只发 Hyperliquid 年度数据报告，不是打新项目方。）, @HLglobal_（Hyperliquid 生态媒体/活动号，内容为访谈与播客剪辑，非项目官方发射。）, @B33Fbanks（个人 KOL 与 HYPERMEAT 播客主持号，赞助商口播为主，非项目官方。）, @NMTD8（2 万粉 Hyperliquid 个人 KOL，兼 Borsa 前端开发者，非独立新项目官号。）, @Keji_Giwa（尼日利亚水上乐园 Giwa Gardens 创始人个人号，内容为园区运营与治安声明，无任何加密发行或可参与额度。）, @recap_spaces（Twitter Spaces 文字复盘媒体号，靠 $5/月订阅变现，无代币发行、无 mint 或参与入口。）, @lifofifo（Ordinals 老项目 ◉RD 团队成员/KOL 个人号，项目已上线运行，非极早期新发行。）, @HyperliquidNews（Hyperliquid 数据聚合新闻号，只做行情与链上数据播报，非项目官方发行主体。）
- 404/失效 (1): @mytradixbot
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3600)：ufNext=262, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['打新']
