# RESULT R3263

- 时间：2026-12-21 02:59 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 96（SmartFollow 17、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 1、五核心栏 KW 1、Mentions 0 + 候选复核 62）
- GetXAPI: balance_total 124.049 -> 123.949 | spendUsdEst≈0.0940
- smartFollow: {"calls": 17, "newHits": 2, "errors": 1}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2114 -> 2164 (kept=50)
- laneReads: {"LayerZero": false, "Tape/电路": true, "GIWA": false, "DogeEVM": false, "BTC": false, "Starknet": false, "kwCore_打新": true, "kwCore_挖矿": false, "kwCore_台子/Meme": false, "kwCore_CAS20": false, "kwCore_GO盘": false, "kwCore_Elysium": false}
- keywordPromoted=23 nonNft=20 | keywordSentToDs=21 | nonKwSentToDs=10 (probed=43)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=1 | dsFallback=false
- docsSynced: true (candidates=388, bytes=2914831)

## 新收录 (0 张)

- 无新增收录

## 观察 / 拒绝

- watch (6): @WhenXInk（官号预告 5,000 个 Forecaster NFT「mint coming soon」，但 $WHENX 代币已在 Sentry 交易，非首次开盘，留观等 NFT 细则。）, @nomilabs（Robinhood Chain发射台，但官号未明确新开盘/白名单开放，暂列观察。）, @TheSuitedApes（Suited Wallet 12.31发布倒计时，但属NFT/钱包生态非纯打新，列观察。）, @tesserafi（抽奖/白名单引擎自身已运营半年非极早期，但官号称与 Nylum 合作的 2222 个 free-mint Genesis NFT allowlist 即将开放，暂列观察。）, @rooqtrade（Robinhood Chain 私募交易层确属极早期（2026-11 建号、fwing 5），但 $ROOQ 已发币并两轮销毁、Round 活动已结束，无未开盘参与点，列观察。）, @MonacoTrading（前沿市场准入平台官号称与 TraderChamber 合作 invite-only early access、more info coming soon，但无自身代币/mint 线索，仅列观察。）
- reject (25): @imagineagi（YC 系 AI 内容代理 SaaS，产品 8/10 月已上线，无代币、无 mint，不属加密打新。）, @ecstacyxyz（线下 Afro House 音乐派对宣传号，非加密项目，无代币或 mint。）, @DogOfInk（Ink 链首个 DOG 已于 7 月上线流通（7 日涨 176%），工具生态成熟，非极早期。）, @duckingnator（个人 KOL 号，发 Ink/Elysium 交易观点，非项目官号，无首发或 mint。）, @SolRanch（Solana Play-to-Earn 游戏已正式上线且在跑代币与赛事，按门槛游戏类不收。）, @Kraktardio（8 月已发 $KRAKTARDIO 并公开合约、已有持币者，此后近四个月停更，非极早期。）, @LooperLands（2023 年起的老牌像素链游，推文以 NFT 抽奖运营为主，非极早期新盘。）, @runeworldfun（多人像素 RPG 游戏，代币已在 pump.fun 上线，按门槛游戏类不收。）, @marksoares（个人号，主要推开源 AI 倡议 affuture.org，非项目官号，无打新动作。）, @IxsFinance（2021年老项目，$IXS已上线并迁移，非极早期。）, @brewdotfamily（BSC发射台已运营100天、多链上线，非极早期。）, @aphrodeldotme（AI agent支付基础设施，非打新/发射台，且已上线。）, @0xHedgehood（2023年老项目，v3已上线，非极早期。）, @ZokiEth（$ZOKI已发币上线，属meme老项目。）, @longbowlend（借贷协议已上线运营，非打新/发射台。）, @opeqio（$OPEQ已发币上线，钱包产品成熟，非极早期。）, @webauthwallet（2022年老钱包项目，已上线多平台，非极早期。）, @rialto_xyz（Robinhood Chain 上股票代币交易聚合器已上线运营多月且有真实成交额数据，属已上线成熟项目，非极早期打新。）, @syra_agent（$SYRA 已在 Solana 发币流通且产品（代理支付/工具市场）运行成熟，属已发币上线项目。）, @GoodCoinRH（$GOOD 已在 Robinhood Chain 发币并持续交易，属已上线 meme 币，无早期打新参与窗口。）, @ANetworkLLC（自称 L1 + 手机挖矿的老式项目，用社区喊单报价（$ANET 报价 $400），COMING SOON 仅是自家钱包，无真实可参与的早期发行。）, @ClutchMarkets（StonkBrokers 发射台已在 Robinhood Chain 运行多月并已发币销毁 6 亿枚，属成熟台子，非极早期。）, @TokyoF（日本 FC 东京球迷个人账号，1 条推文、2010 年注册，与加密打新无关。）, @rooqtr（0 推文、0 粉丝、无简介的空号，仅被其他账号提及，无任何项目线索。）, @MicronCEO（美光科技CEO个人高管号，内容为半导体投资与芯片工厂新闻，非加密打新项目，且非极早期。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3264)：ufNext=2164, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['Elysium']
