# RESULT R2867

- 时间：2026-12-12 20:01 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 145（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 50）
- GetXAPI: balance_total 43.483 -> 43.33 | spendUsdEst≈0.1430
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1016 -> 1066 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=64 nonNft=60 | keywordSentToDs=15 | nonKwSentToDs=10 (probed=58)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=5 | dsFallback=false
- docsSynced: true (candidates=434, bytes=3011669)

## 新收录 (2 张)

- z0network｜z0｜@z0network｜挖矿｜focus:false｜links.x=https://x.com/z0network｜官方推特，隐私PoW链主网当日刚上线，仍可立即参与合并挖矿，属极早期挖矿机会。
- rothsolxyz｜RothSol ($Roth)｜@rothsolxyz｜台子/Meme｜focus:false｜links.x=https://x.com/rothsolxyz｜官方号仍处极早期（粉丝425、推文129），Solana AI 发射台仍在运营、可参与互动与发射，符合新收录两条门槛

## 观察 / 拒绝

- watch (1): @ZeroKnownHQ（官号极早期（48 粉/31 推）且有 $ZKN v2 预告，但主体是代币安全检测 API 基础设施，先列观察待其代币正式开放）
- reject (22): @Hector001X（个人NFT爱好者账号，仅发Gm/申请白名单等闲聊，非项目官方推特，无自有代币发射。）, @morenatiyahh（拉各斯模特/创意总监个人账号，生活化内容，无加密项目或发射。）, @yaowenjiaozi_（KOL/社区CM个人号，发游戏体验与撸空投见闻，非项目官方推特。）, @galenlowkey（个人账号发高杠杆perp构想长文，无项目名/官网/代币，非项目官方推特。）, @IMDK312（个人交易/研究员KOL，晒他人代币涨幅与行情观点，非自有项目官号。）, @ittaia（分布式算法学者个人号，发密码学/哈希签名科普，非打新项目。）, @Graham_008（个人账号，讨论AI agent并推广@PayAINetwork，非自有项目官号。）, @Mcatxmr（$MCAT自述已在Stonkfun上线，属已发币上线项目，非极早期。）, @Qepe_OnSol（已有CA与dexscreener交易链接，属已发币上线memecoin，非极早期。）, @BreathOfEstova（像素 MMORPG 已在 Monad 公测上线（Public Alpha LIVE），属游戏非打新，不收录）, @crypto_ninjas（加密媒体/资讯号，仅报道 CAS20 等新闻，非项目官方发行方，按规则不收）, @playcambria（$RSGP 已上线并在 OpenSea 交易、Prelaunch Season 已开启，属已发币老游戏，不收）, @Dogepay_DRC20（2023 年老项目，DRC-20 代币与 DPAYMARKET 商城均已上线运营，非极早期打新）, @NoosProtocol（NOOS 代币与主网已运行，正调整排放并撤出 DEX 流动性，属已发币老项目）, @rwaperp（官号宣布 12/11–12/20 进入 reduce-only、停止入金与新开仓，当前不可参与）, @Payward（Kraken 母公司、2013 年起的老牌金融集团，非极早期项目）, @flarememecoins（独立第三方 Flare 数据/资讯号（自称 facts not advice），非项目官方发行方）, @qivaliseu（欧元稳定币项目，面向合作方发行，非极早期打新机会。）, @Anchorage（老牌加密托管银行，基础设施，非打新项目。）, @RWA_xyz（RWA数据平台，已成熟运营，非极早期打新。）, @TheDiamondLiss（个人账号，NFT社区合作经理，非项目官号。）, @OndoPerps（Ondo旗下永续合约交易平台，已上线交易，非极早期打新。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R2868)：ufNext=1066, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['GO盘']
