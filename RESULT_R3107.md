# RESULT R3107

- 时间：2026-12-17 21:00 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 143（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 2、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 139.935 -> 139.773 | spendUsdEst≈0.1410
- smartFollow: {"calls": 18, "newHits": 2, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 548 -> 598 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=63 nonNft=61 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=48)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=430, bytes=2921352)

## 新收录 (4 张)

- drowzyapesstory｜Drowzy Apes Story｜@DrowzyApesStory｜打新｜focus:false｜links.x=https://x.com/DrowzyApesStory｜官号自宣 1,111 枚 Robinhood Chain 免费 mint 且 WL 已开放、仍可参与，极早期新卡
- onlyfunxo｜Only.fun｜@onlyfunxo｜台子/Meme｜focus:false｜links.x=https://x.com/onlyfunxo｜极早期官号（tw=1、fol=9）发布视频预告并给出独立官网，项目定位明确，按极早期官号预告收录
- block-brats｜Block Brats｜@Block_Brats｜打新｜focus:false｜links.x=https://x.com/Block_Brats｜官号自宣 WAITLIST IS LIVE（500 分保 WL），尚未铸造、仍可参与，符合新收录门槛
- dramachain3｜DramaChain｜@DramaChain3｜打新｜focus:false｜links.x=https://x.com/DramaChain3｜官号明确公告 DC 生态节点 Pass NFT 于 12-20 20:30 CST 首轮 mint，仍可参与，属极早期打新。

## 观察 / 拒绝

- watch (3): @ladyzeraone（纽约艺术家个人号，艺术商店/雕刻发售预告模糊，非链上 mint 发行主体，暂列观察）, @whalynxyz（官号0推文、仅2粉，无任何官号预告或可参与动作，仅第三方标签提及，暂列观察。）, @Hansaonelysium（官号零推文、3粉，无任何预告或可参与动作，暂列观察。）
- reject (27): @HeliusLabs（Solana 基础设施母公司号，无原创内容、无打新/发售预告，基础设施不收）, @igaincurrency（个人交易者/KOL 吐槽账号，无项目官宣与任何 mint/发射预告，个人号不收）, @HashlessZero（个人号（自述首个 Genesis 区块铸造者、多个 DAO 的 CM），非项目官方发行号，无 mint 预告）, @blinkers（0 条推文、无官网无简介无任何线索，无法核实项目或参与方式）, @olayiwolabuilds（个人软件工程师账号，内容为日常吐槽与转推，无项目主体与发售预告）, @rumptycloud（主权云基础设施/云厂商官号，发 CLI 与 MCP 技术更新，基础设施不收）, @perptools（已上线运营的成熟 perp DEX（DEXTools 官方），非极早期打新项目。）, @pandorfsol（个人开发者号，内容为 GIWA 测试网交互记录，非项目官号。）, @crypto_ninjas（加密新闻媒体号，非项目官号，不属打新标的。）, @swarmiumio（Elysium 上 AI agent 基础设施项目，属基础设施类，按规则不收。）, @extendedapp（已上线成熟 perp DEX，已发 XTEN 代币并运行回购，非极早期。）, @pacifica_fi（已上线成熟 perp DEX（Arbitrum 上线），非极早期打新项目。）, @OndoPerps（Ondo 旗下已上线成熟 perp 产品，非极早期打新项目。）, @dYdX（dYdX 是运营多年的老牌 perp DEX，已发行代币且治理成熟，不符合「极早期、仍可参与」的收录门槛。）, @edgeX_exchange（edgeX 是已有 5 万粉丝、正在开展 Copy Trading 和补贴活动的成熟 perp DEX，并且已经发放 $EDGE 空投；因而不是极早期项目。）, @tradeparagon（Paragon² 已通过 Hyperliquid 上线多个市场（2Y、HYPE²），当前处于成熟运营期，不能算极早期可参与项目。）, @popdex_（PopDEX 已上线三个月、累计 OI 超过 1.2 亿美元，并持续进行交易杯和空投式激励，属于成熟项目，因而不收录。）, @risextrade（RISEx 是 RISE 链上已上线的现货和永续交易平台，拥有近 4 万粉丝并持续做积分活动，属于成熟老项目。）, @PhoenixTrade（Phoenix 是 Solana 上已有 3.6 万粉丝的成熟永续合约交易所，而且已经上线并持续上架新资产，不属于极早期。）, @bulktrade（BULK 是已有 4 万粉丝、交易量稳定的全球市场永续平台，产品早已上线，不属于极早期可参与项目。）, @DecibelTrade（Decibel 已在 Aptos 上线 10 个月、累计成交 100 亿美元，属于成熟永续交易所，不是极早期项目。）, @Poly_Perps（Polymarket Perps 是依附于成熟平台的行情永久合约产品，已可正常交易，因而不属于极早期仍可参与的项目。）, @QFEX（QFEX 是已上线 24/7 全球股票永续交易所的成熟项目，并持续发放返佣奖励，不属于极早期仍可参与的项目。）, @Canborsa_DEX（这是已上线并稳定运营的 Canton 生态永续 DEX，累计永续交易量超过 1 亿美元；官号只发布交易赛和创作者激励，没有代币发行、预售或白名单参与窗口。）, @MonacoTrading（这是已经上线并有成交量的新市场交易产品，累计交易量 1 亿美元；所谓“get ready”只是产品功能预热，不是代币发行或白名单招募。）, @ekidenfi（这是 Canton Network 上已经上线运营的机构级永续交易平台，推文只宣传抵押品合作和 XP 积分；没有代币发行、mint 或白名单入口。）, @Hertzflow_xyz（测试网已经结束，主网 Arc 已上线股票与永续交易；Genesis Vault 绑定 X 是存量积分活动，不是可参与的新发行或 mint。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3108)：ufNext=598, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['GO盘']
