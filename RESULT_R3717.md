# RESULT R3717

- 时间：2026-12-30 18:46 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 164（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 64）
- GetXAPI: balance_total 109.194 -> 109.186 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 18, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2995 -> 3045 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=60 nonNft=58 | keywordSentToDs=23 | nonKwSentToDs=9 (probed=66)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=2 | dsFallback=false
- docsSynced: true (candidates=447, bytes=3063506)

## 新收录 (2 张)

- unchaineddaniel｜ElliesOnSol（@ElliesOnSol）｜@UnchainedDaniel｜打新｜focus:false｜links.x=https://x.com/UnchainedDaniel｜创始人官号亲述 @ElliesOnSol 重生于 Solana：5,555 枚、老持有者 1:1 空投、指定社区免费 mint，官号明言 mint/空投细节 soon，属仍未开盘可参与的极早期 NFT 打新（无具体钟点不构成不收录）。
- fx100perp｜FX100｜@FX100Perp｜台子/Meme｜focus:false｜links.x=https://x.com/FX100Perp｜AladdinDAO 出品永续 DEX，官号确认公开测试网在线可直接交易、主网与代币未发，仍属早期可参与。

## 观察 / 拒绝

- watch (5): @HumanBehindArt（官号 2026-12-23 新建、官网已上线，但官号 0 推文、无任何预告，仅创始人在个人号提及，按“官号自己没说话”只列观察不建卡。）, @MintFable（极早期 NFT 社区号（2026-10 建、253 粉）主要在代发 GTD/白名单抽奖，参与窗口存在但无自身发行或项目预告，先列观察。）, @luciaprotocol（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 官号明示 $LCI 尚未 TGE（定于 2027 Q1），Season 1 空投与 Pre-TGE 活动进行中且仍可参与，属极早期可参与打新。）, @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: DogeOS 背书的极早期代币发射台，测试网已全面开放，可实际创建/交易代币，属仍可参与且官号持续发预告的早期项目。）, @auralaunchorg（命中基础设施/Marketplace 规则兜底转 watch | DS原判: LitVM 上官方募资/发射台，公开测试期仍在进行且官号预告主网临近，属极早期仍可参与项目。）
- reject (25): @Rjofficialearn（个人 KOL/推广号，内容为 Binance 活动返利与晒收益，无自有项目或发行预告。）, @Gabyyweb3（AI 研究员内容号，仅发布 AI agent 行业分析与观点，无自有项目或发行预告。）, @Yhubee__（社区经理/KOL 号，转发与推广 Parimatch、GAIB、Optimism 等，无自有极早期发行。）, @MeeCrypt（CMC 认证创作者/大使号，推广 deficom、Parimatch 等第三方产品，非项目官号。）, @0xHyouka（KOL/大使号，发 GeneraNetwork、RocX 邀请与返利内容，无自有项目或发行预告。）, @AlexBirgSM（内容创作者号，发布 EntropyIO 交易行情与创作者计划，非项目方且无新发行。）, @M_Yunus_A（Web3 内容创作者号，推广 Canborsa DEX 等第三方，无自有项目或发行预告。）, @mlosap（个人号（Palantir CISO），仅发网络安全建议，与加密打新无关。）, @Karlsen_Labs（Karlsen 为已主网上线多年、$KLS 已流通的 GPU PoW 项目（节点更新/AI/交易所均在运行），属老项目已发币，不符合极早期仍可参与的新收录门槛。）, @nadoHQ（Kraken 团队在 Ink 上已上线的现货/永续交易所，有真实交易量与排行榜活动，属已发币/成熟产品，无打新或早期参与机会。）, @Treggs6（个人 KOL 账号（前 Flash Trade 风控），内容为代币叙事评论并宣传其所在发射平台，个人号不收。）, @OnChainGm（多链领水/跨链任务聚合平台，已上线运行于 Robinhood、Ink 等多链，属成熟工具站，无自身打新事件。）, @tydroHQ（Aave 支持的 Ink 链借贷市场，TVL 已破 10 亿美元并上线 Kraken Pro，属成熟 DeFi 产品，无打新机会。）, @BOCCHI_GDL（日本偶像团体「BOCCHI。」官方账号，内容为演出与门票日程，与加密打新完全无关。）, @ZeroScanNet（社区自建的 Zero 链区块浏览器/质押数据工具，属基础设施，无自身发行或参与机制，亦非 LayerZero 官方账号。）, @caissonone（X Layer 发射台虽极早期，但官号自述平台代币已上线流通（$182K 成交、167 持币），已过打新阶段。）, @Quotrons404（ERC-404 合集早已在 Ink 上线并在 OpenSea 二级成交（1.9–2.6 ETH），非极早期打新。）, @NFTX_（2020 年创建的老牌 NFT 流动性协议，产品与社区成熟，非极早期新项目。）, @0xOBSlDlAN（个人行情速报/KOL 号，非项目官号，内容为宏观与二级市场资讯，非打新主体。）, @DannyHongBlog（个人号；其 NFT 艺术项目 @HumanBehindArt 官号 0 推文，暂无可核实的打新线索。）, @etherfuse（2016 年创建、产品已在墨西哥与 Stellar 落地的 RWA 稳定债项目，属已上线老项目。）, @0xBiZzy（个人交易员/KOL 号，内容为 pump.fun 交易心得，非项目官方账号。）, @AstraCoreGlobal（多链钱包产品号（基础设施），2023 年创建，推文主要为第三方项目 $CALLDOG 预售导流，非极早期打新。）, @RWAFoundation_（该账号是 RWA 赛道的资讯和数据媒体号，账号自 2018 年创建、已很成熟，没有 mint、预售或测试网等任何可参与入口，不是极早期项目，因此不收录。）, @blueshirt666（该账号是个人 KOL 号，内容为 BTC 观点、越南监管点评和直播推广，没有项目官方 mint 或预售预告，个人号不收。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3718)：ufNext=3045, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['GO盘']
