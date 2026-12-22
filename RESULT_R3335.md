# RESULT R3335

- 时间：2026-12-22 15:01 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 91（SmartFollow 17、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 1、五核心栏 KW 2、Mentions 0 + 候选复核 56）
- GetXAPI: balance_total 118.711 -> 118.612 | spendUsdEst≈0.0890
- smartFollow: {"calls": 17, "newHits": 2, "errors": 1}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2597 -> 2647 (kept=50)
- laneReads: {"LayerZero": false, "Tape/电路": false, "GIWA": true, "DogeEVM": false, "BTC": false, "Starknet": false, "kwCore_打新": true, "kwCore_挖矿": false, "kwCore_台子/Meme": false, "kwCore_CAS20": false, "kwCore_GO盘": false, "kwCore_Elysium": true}
- keywordPromoted=18 nonNft=16 | keywordSentToDs=18 | nonKwSentToDs=10 (probed=38)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=8 | dsFallback=false
- docsSynced: true (candidates=353, bytes=2870057)

## 新收录 (1 张)

- origiodotfun｜Origio｜@origiodotfun｜打新｜focus:false｜links.x=https://x.com/origiodotfun｜官方账号刚建立 2 天（12-21 建号，仅 2 条推文），发布图文预告，定位 AI agent 链上身份护照，Solana 生态极早期且尚无代币，仍可参与。

## 观察 / 拒绝

- watch (2): @sloptokme（AI agent 内容/发币平台已在运营，平台内代币 $SONA 已上 DexScreener；仍处早期并持续发新功能，本轮暂列观察，等待官方给出平台代币/新开放窗口。）, @kitto_fi（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 官方账号 12-20 新建、仅 10 条推文，官网已上线可创建 AI 身份，并明确“Coming soon on @RobinhoodCrypto”，对应官号自行发布预告，属于极早期仍可参与。）
- reject (25): @banthropicz（官方账号已在 12-21 宣布“we are live on solana”，代币已上 DexScreener，属于已发币上线，不是未开盘打新。）, @clickdottrade（已有 305 条推文、8k+ 粉丝，Web/Telegram 产品已上线并获 VC 投资，属于成熟交易终端，不是极早期可参与打新项目。）, @mcoinchecker（该账号是个人叙事 KOL 评论号（1913 推、2024 年建号），非项目官方账号。）, @FasterMultiplay（开源 GTA 多人游戏项目，属于游戏类且无代币打新安排，按规则不收。）, @twxapi（X/Twitter 数据搜索 API 服务商，属于工具/基础设施类，不是打新项目。）, @SAFEMARSMISSION（$SAFEMARS 已在 Solana 发币上线并附 DexScreener 链接，属于已发币 memecoin 梗币，且借用 SafeMoon 旧梗，风险高。）, @meowi_org（$MEOWI 代币已发币上线（pump.fun 地址明确，并宣布 ATH），属于已发币老梗币，不是未开盘打新。）, @maestrobots（2021 年老牌交易机器人，Maestro One 已上线运行，非极早期、无打新参与窗口。）, @wacky_ville（2025 年成立的 NFT 艺术合集，已铸造并在二级市场成交，非极早期打新。）, @deltaliquidity（DeFi 流动性管理工具，Automations 已正式上线且已有 1 万关注，非极早期。）, @HyperliquidPC（政策倡导/游说机构账号，只发监管意见函，无任何代币或发射活动。）, @hypurrworld（免费 3D 社交游戏世界，官网与新站点已上线，游戏类且非极早期，按规则不收。）, @Hyperliquid_ES（西班牙语社区资讯号，只做数据解读与活动宣传，非项目官方发射主体。）, @Hypurr_eu（欧洲线下聚会社区号，内容为 meetup 与人物介绍，非项目官方。）, @entropyIO（已融资 1400 万美元、产品在 Hyperliquid 上线交易，非极早期。）, @tradeparagon（Paragon 交易市场已在 Hyperliquid 上线多个永续标的，属成熟产品。）, @unitxyz（Unit 资产代币化层 2026 年初已在 Hyperliquid 上线运营，属成熟基础设施。）, @HyperliquidR（Hyperliquid 研究型媒体号，只发季报与数据看板，非新项目/打新，无任何可参与发行。）, @HLglobal_（Hyperliquid 访谈/播客媒体号（HL Radio），内容为人物采访，非早期可参与项目。）, @AComeau15（个人号（senpi.ai 创始人），内容为个人项目与观点，按规则个人号不收。）, @ripiohq（13 年历史的 LatAm 支付合规公司 B2B 号，基础设施类，非极早期打新项目。）, @hlnames（.hl 域名 NFT 已在 Hyperliquid/Elysium 上线并持续销售，属已上线老项目，非极早期。）, @HyperliquidCH（Hyperliquid 瑞士线下社区号，只组织聚会，非项目方，无发行。）, @hl_eco（Hyperliquid 数据看板与教育站（hl.eco），基础设施/媒体类，非极早期项目。）, @gianmarco_xyz（个人号（Phantom 合作相关），几乎只转推，无项目发行信息，按规则个人号不收。）
- 404/失效 (1): @Hyp
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3336)：ufNext=2647, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['挖矿']
