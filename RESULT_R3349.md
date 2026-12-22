# RESULT R3349

- 时间：2026-12-22 22:05 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 137（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 116.753 -> 116.743 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 2, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 180 -> 230 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=41 nonNft=35 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=39)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=356, bytes=2874316)

## 新收录 (4 张)

- bework-pro｜Bework Pixel｜@Bework_pro｜打新｜focus:false｜links.x=https://x.com/Bework_pro｜极早期官号（tw=2/fwing=9）自宣 5,000 pixel NFT 的 GTD 免费 mint，定于 12/23 OpenSea(Robinhood Chain) 铸造，仍可参与。
- goldiesnftart｜Goldie / Gary Ghosts V2｜@GoldiesNFTart｜打新｜focus:false｜links.x=https://x.com/GoldiesNFTart｜官号确认 Gary Ghosts V2 当日 8AM 免费 mint 后公开 0.007 ETH，属极早期可参与 NFT 打新。
- r0computer｜r0.｜@r0computer｜打新｜focus:false｜links.x=https://x.com/r0computer｜Base 上可验证隐私 AI 项目，官号极早期且已发布 SDK/MCP 并预告 soon on Base，可参与。
- chronosealtech｜Chronoseal｜@chronosealtech｜打新｜focus:false｜links.x=https://x.com/chronosealtech｜Robinhood Chain 上 AI 交易信号验证项目，官号极早期（tw=3）且已发布产品预告，可参与。

## 观察 / 拒绝

- watch (5): @stx_app（CFTC 监管预测市场产品，美国早期访问从 waitlist 滚动开放、仍可加入，但非代币/mint 打新，暂列观察。）, @officenoun（每日发布 CC0 艺术/免费 art note 的 meme 项目，非新一轮开盘打新，暂列观察。）, @StarkQuanta（命中基础设施/Marketplace 规则兜底转 watch | DS原判: Starknet 上无许可 NFT 发射台，官号已宣布主网上线并开放铸造，极早期可参与。）, @freedom_browser（去中心化浏览器已获 41 万欧融资并开放 TestFlight，但无代币或 mint 预告，暂列观察。）, @FabricBloc（Sui 上 agent 支付基础设施，官号仅开放 feature access 申请，无代币或 mint 预告，暂列观察。）
- reject (25): @recmo（个人区块链研究者号（Remco/2π），推文为 ZK/ProveKit 技术讨论，无代币、mint 或参与入口，非打新项目官号。）, @stanisloou（clanker 生态的个人 KOL/内容号，非项目官号，主页为各类 meme 币分析，无自有打新。）, @avioprotocol（$AVIO 已在 Base/Robinhood Chain 上线交易，属已发币上线，不再符合未开盘打新门槛。）, @CubaneSpace（FHE 机密计算/加密数据库基础设施项目，属基础设施且无代币/mint 打新，予以排除。）, @its_phobia（个人 KOL/交易者号，主要转发 17 条并为 @fomo 拉推荐，无自有打新项目。）, @xfilesboy（个人交易/yapper 号（@tryfomo、@TroupeFTM），推文为口嗨与转发，无项目打新。）, @VickyQi17（个人增长/KOL 号（Ink、Nado、Kraken 华语区），非项目官号，无自有打新。）, @MynerBtcMining（已发币上线Raydium并公开售卖，属已上线老项目，非极早期打新。）, @packedcc（已上线运营的创作者终端产品，非极早期打新项目。）, @perptools（已上线运营的perp DEX，属老项目，非极早期。）, @Nodaltracesi（已上线运营的链上代理基础设施，非打新发行项目。）, @Testnetly（测试网聚合媒体/工具号，非项目方打新发行。）, @RollAMate（已上线运营的EVM虚拟链基础设施，非极早期打新。）, @Blockpaws88（无任何推文与官网，无官号预告，无法确认项目。）, @TycoonsGo（Web3社交游戏平台，游戏类不收。）, @voutwallet（已上线运营的比特币RGB钱包，非极早期打新。）, @93bitmap（个人KOL号，非项目官方号，且为Tape生态老玩家。）, @thomasmc（个人开发者账号，内容为 Lean4 形式化验证与 AI 研究，非项目官号打新。）, @hackhackai（Solana AI 审计服务已运营并获奖，属基础设施服务，非极早期打新。）, @JoshuaSWarren（个人号，内容为本地 AI 开源模型与推理引擎，非加密打新项目。）, @usebido（采购软件项目已获 Colosseum 25 万美元投资并运营中，非极早期打新。）, @Anonrouterai（已上线运营的私有化 AI API 路由基础设施（开源 CLI/benchmarks 已发布），无代币、无白名单、无 mint，不属打新标的。）, @meridianinfer（12-22 新建的开源 Solana 程序校验器开发号，全部为提交日志，无代币、无激励、无任何参与入口，且无官网仅有 GitHub。）, @seanxeai（$SEANXE 已于 12-22 在 Robinhood Chain 发币上线，已过打新阶段；产品为交易策略回测工具，非新发射标的。）, @Kvothe_Web3（个人账号（Bastian Milan），Rattlesnake 属研究型 sBPF 编译基础设施，非项目官号、无代币或可参与发行。）
- 404/失效 (1): @solcmine
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3350)：ufNext=230, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['打新']
