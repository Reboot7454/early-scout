# RESULT R3145

- 时间：2026-12-18 15:59 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 138（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 18、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 133.032 -> 132.881 | spendUsdEst≈0.1360
- smartFollow: {"calls": 18, "newHits": 3, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2448 -> 2498 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=89 nonNft=80 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=43)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=434, bytes=2937662)

## 新收录 (4 张)

- diogeneselysium｜Diogenes｜@DiogenesElysium｜Elysium 生态｜focus:false｜links.x=https://x.com/DiogenesElysium｜Elysium 上首个预测市场发射台，官号极早期（12-06 创号 177 粉），合约已部署、用户可自建预测市场，仍可参与。
- stray-fi｜Stray Finance｜@stray_fi｜Elysium 生态｜focus:false｜links.x=https://x.com/stray_fi｜官号极早期（2026-11-11 创号、267 粉），Hyperliquid 深度/区间数据产品已上线并在 Montra 发射 $STRAY，仍可参与。
- tradiondotfun｜Tradion｜@tradiondotfun｜Elysium 生态｜focus:false｜links.x=https://x.com/tradiondotfun｜官号自称并已实际部署 Elysium 合约（V2 赛季合约+链上交易记录），AI agent 实盘交易赛仍开放报名与赞助加注，属极早期 Elysium 应用项目。
- usebasisxyz｜Basis｜@usebasisxyz｜Elysium 生态｜focus:false｜links.x=https://x.com/usebasisxyz｜官号声明 Basis 已在 Elysium 上线（Delta 中性 HYPE 金库，现货在 Elysium、空头在 Hyperliquid），并公布预编译改造方案，属极早期 Elysium 生态项目。

## 观察 / 拒绝

- watch (8): @galileilabsFV（2026-12-17 新建的研究实验室官号，仅发 Rocq4All 论文与「well funded soon」，无任何 mint/预售/白名单入口，待其真正开放参与再收录。）, @boboboro_roboto（账号极新（12-14 建）且被 Discord #alpha-1 捕获，但抓不到任何推文、无官网与 bio，无法确认项目定位与参与方式，暂列观察。）, @orisondev（有独立官网 orison.dev 与 @OrisonLabs 归属、Discord #alpha-1 捕获，但零推文无任何 mint/白名单/参与说明，本轮重判后仍不满足「仍可参与」，列观察。）, @PRH_Labs（官网与 bio「Tokenized culture online」暗示代币化文化方向，但零推文无任何参与信息，且 1873 粉对 0 推数据异常，本轮重判为观察。）, @harmonixfi（2023 年成立的收益优化老项目、App 已上线，Elysium Arbitrage Vault 仅处开发中「more soon」，暂无参与入口，列观察。）, @Numpayapp（Elysium 上跨境支付应用已上线且首轮 2.5 万美元活动已结束，非极早期，本轮仅有「Arc Next」模糊预告，先观察。）, @swarmiumio（命中基础设施/Marketplace 规则兜底转 watch | DS原判: Elysium 上 AI agent 集群运行时，官号极早期（12-08 创号、75 粉），dapp 免登录可试、SDK 开源，正参加黑客松。）, @unseendotmoney（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 官号明确其私募永续已在 Elysium 上线并进入 Elysium 预编译黑客松，链上交易量与回购数据公开，属极早期 Elysium 生态项目。）
- reject (22): @madebyshun（创始人个人 builder 号，非项目官方号；其 Quadra launchpad 已上线并产生交易与回购，非极早期可参与阶段。）, @eric_kabrams（Anthropic 生命科学负责人个人号，发公司科研新闻，非打新项目官号。）, @MazeOfGains（@inkonchain 上的链游（Onchain Heroes 生态），属游戏类，按规则不收。）, @SlaterHeil（KAST 增长负责人个人号，行业观点与招聘吐槽为主，非项目官号。）, @chip_in__（链上推理/算力撮合市场，属基础设施，当前仅有容量列表页无代币或 mint 入口，规则不收。）, @arney（blockchain.com BD 负责人个人号，做市场/上市/托管业务推广，非项目官号。）, @abliondotai（已发币上线并持续回购销毁，属已上线老项目，非极早期打新。）, @perptools（已上线永续 DEX 且 Season 2 进行中，属成熟项目非极早期。）, @contrarian_hq（机器人研究实验室，非加密打新项目，且无任何推文与预告。）, @crypto_ninjas（新闻资讯媒体号，非项目官号，按规则媒体/KOL 不收。）, @Bound_Exchange（Beta 已上线 Hyperliquid 且需 DM 申请，属已上线产品非极早期。）, @flarememecoins（Flare 生态数据/资讯聚合号，非项目官号，无打新标的。）, @robtmb1（个人 KOL 号，推广已发币 meme，非项目官号。）, @karlinlabs（科学自动化基础设施实验室，非加密打新项目，且无推文。）, @caliofun（Elysium 上发射台已上线运营并参与黑客松，属已上线产品非极早期。）, @ApyPulsePro（DeFi 收益数据追踪媒体号，非项目官号，无打新标的。）, @DogiDrc20（2023 年即已发币上线的 DRC20 老项目，现处社区维护/行情自述阶段，非极早期、无新增参与口。）, @Bcrypto00（个人 meme 喊单/发币号（自称 BABYCATE dev），代币已在 pumpfun 类平台付 DEX，非极早期项目官号。）, @OrdoLabs_（YC F26 的湿实验室自动化 AI 初创，非加密项目、无代币或打新参与口，属基础设施类排除项。）, @faceofsol（个人 meme KOL 号（12k 粉、7.2 万推），仅发「COMING SOON」与个人 PFP 网站，无项目实体或参与机制。）, @0rxbt（个人开发者号（19/20 为转推），aixbt、ubik gold 均属已上线产品，非极早期项目官号。）, @dumbnamenumbers（个人号（Genius 联创、Facet/0xFacet 联创 Tom Lehman），内容为 EIP-8182 与隐私科普及个人叙事，非可参与的极早期打新项目。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3146)：ufNext=2498, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['挖矿']
