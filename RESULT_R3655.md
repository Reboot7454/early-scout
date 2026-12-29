# RESULT R3655

- 时间：2026-12-29 10:16 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 140（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 110.532 -> 110.526 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 3012 -> 3062 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=45 nonNft=44 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=40)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=446, bytes=3051196)

## 新收录 (2 张)

- nonceworks｜Nonceworks｜@nonceworks｜挖矿｜focus:false｜links.x=https://x.com/nonceworks｜12-29 新建官号（fwing=1）的以太坊链上 PoW 挖矿项目，$NWK 刚开始产出且全网仅 5 名矿工，0.025 ETH 即可入场，极早期仍可参与。
- orbinumnetwork｜Orbinum Network｜@orbinumnetwork｜打新｜focus:false｜links.x=https://x.com/orbinumnetwork｜极早期L1，官号明确「Mainnet is still ahead」并开放测试网任务与积分，仍可参与

## 观察 / 拒绝

- watch (2): @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: DogeOS上极早期发射台，官号确认testnet已开放、可创建并交易代币，仍可参与。）, @auralaunchorg（命中基础设施/Marketplace 规则兜底转 watch | DS原判: LitVM上极早期发射台，官号发「Mainnet is closer than you think」预告且公开beta仍可参与）
- reject (30): @SubwayRunCoin（官号已宣布 SUBWAY RUN 及 $RUN 正式上线，并贴出 pump 合约地址；项目已发币上线，按规则不收录。）, @CrabStar_io（2026 年 4 月建立的 Solana 社区项目，$CRAB 与免费浏览器游戏已长期运行，属老项目+游戏类，不收录。）, @runmoney_app（2024 年已上线的 Base+Aave+Strava 存 USDC 跑步赚息产品，属成熟 DeFi 应用且无代币发射，不收录。）, @CyberBu11（个人 NFT 收藏与交易 KOL 账号，非项目官方号，按规则不收录个人号。）, @QuestAndTrade（虽为 12-27 新建极早期官号，但 $EGGS 已开盘交易且属浏览器 RPG 游戏，按「游戏、已发币上线不收」拒绝。）, @HeyResearch（2022 年起运营的 Robinhood Chain 开发者情报与合约审计平台，已有 $HEY 代币及付费服务，属成熟老项目。）, @playlumenfield（免费浏览器像素农场游戏（2.0 已上线、Road to Beta 活动进行中），无代币发射，属游戏类不收录。）, @farmingfungame（2024 年创建的老账号，官号明确声明无代币、无空投、无收益，且仅 1 条原创推文，属游戏类不收录。）, @renaissCLTB（2022 年起运营的收藏品代币化协议，已上线 Binance Wallet 并有 9700+ 关注，属成熟老项目；与 @Stoxesfun 仅为「coming soon」合作预告。）, @Oringold_（个人KOL号，仅分享CAS20叙事与行情，非项目官号，不建卡。）, @HODLonAnubis（已上线并达2000万美元市值的老meme，非极早期可参与项目。）, @RGB_Pioneers（RGB生态资讯聚合媒体号，非项目官号，不建卡。）, @MrDegenWolf（个人KOL号，仅评论他人项目，非项目官号。）, @AstraCoreGlobal（钱包基础设施产品，非打新/发射台，且非极早期。）, @HumanBehindArt（零推文，无任何官号预告或可参与信息。）, @meleemarkets（已上线预测市场平台，非极早期打新项目。）, @EKG369PLS（PulseChain行情/DEX工具，非打新发射台或可参与发行项目。）, @Anubis_Labs（Anubis生态孵化器/资本机构，非极早期可参与打新项目。）, @inkbitsv4（官号0推文、无任何预告内容，仅bio提及onchain collectibles，无实质项目信号）, @MidasHandxyz（已上线LitVM测试网交易产品，属已运行DeFi协议，非极早期打新）, @bittensor（Bittensor为成熟老项目，非极早期，且官号仅转推）, @grapegodcoin（$GRAPEGOD已fair launch上线并运行meme竞赛，属已发币项目）, @Rocket_Swap_（RocketSwap为已运行DEX产品，非极早期打新）, @clanker_world（clanker.world为成熟代币发射平台，已大规模运行，非极早期）, @SaimunSiam03（个人KOL号，内容为社区请求与TapeOut讨论，非项目官号）, @zkcodex（zkCodex为已运行钱包追踪/任务平台，非极早期打新）, @TapeA（0 关注、0 推文的空壳账号，仅因用户名含 Tape 撞名被扫出，非项目官方号，无官网无简介）, @web3xJQ（个人 BTC 日内交易与链上项目介绍 KOL，非项目官方号，无自营代币或发射/预告）, @BruceBlue（TapeOut 社区基金会相关个人号（前VC、AI研究者），属个人KOL与研究者，非项目官方号，无打新或代币发射）, @Jackie1101081（AI 游戏创业者个人号，内容为行业随笔、农村观察与AI游戏/训练数据集，非加密打新项目官号，游戏类按规则不收）
- 404/失效 (1): @giwa
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": "err"}
- 下一轮轮换 (R3656)：ufNext=3062, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['挖矿']
