# RESULT R3019

- 时间：2026-12-16 00:29 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 145（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 3、五核心栏 KW 6、Mentions 3 + 候选复核 68）
- GetXAPI: balance_total 13.366 -> 13.197 | spendUsdEst≈0.1430
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2382 -> 2432 (kept=50)
- laneReads: {"LayerZero": false, "Tape/电路": false, "GIWA": true, "DogeEVM": false, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=56 nonNft=48 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=59)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=395, bytes=2836465)

## 新收录 (3 张)

- qbitradar｜QBIT｜@QBITradar｜打新｜focus:false｜links.x=https://x.com/QBITradar｜12-15新建的极早期官方账号，定位Ethereum上10,000个量子生物搜寻活动，未发币未开盘仍可参与
- pepegameshub｜PEPEGAMES｜@PepeGamesHub｜台子/Meme｜focus:false｜links.x=https://x.com/PepeGamesHub｜官号明确宣布 $PPG 将先在 FLAP 公平发射、自有 meme 发射台仍在开发，属极早期且仍可参与
- thezoobc｜ZooBC｜@TheZooBC｜打新｜focus:false｜links.x=https://x.com/TheZooBC｜其官方推特正在推 Genesis Supporter 预售第二阶段（25% 折扣），主网尚未上线、仍可参与，属于官号自述的预售首发。

## 观察 / 拒绝

- watch (3): @Grid_Compute（极早期去中心化算力DePIN项目，有独立官网但零推文、无代币或发行预告，属基础设施暂列观察）, @QwaddlePad（命中基础设施/Marketplace 规则兜底转 watch | DS原判: Robinhood Chain首个后量子NFT发射台，官号明确Genesis免费mint 12-18 13:00 UTC且WL开放，极早期可参与）, @outrun_market（官号 0 条原创推文、仅转推，官网 outrun.market 上没有任何开盘或 mint 预告，暂列观察；本轮不建卡）
- reject (28): @doohambba（韩国IP形象账号，最新推文明确声明未发行任何NFT或代币且与相关账号无关，非加密项目）, @Mal0www（个人KOL喊单号，bio为pump.fun个人主页，发的是已上线代币的复盘而非项目官号）, @ohansay（个人账号（sohan @c5rcorp），推文为实验室设备见闻，与打新无关）, @wolfxzen（个人KOL（AI memetic researcher），内容为Skynet等叙事评论，非项目官号）, @explabsai（YC S26 开源AI网关公司已上线付费产品，属AI基础设施非打新项目，无代币发行）, @0xpips_（个人账号，全为转推零原创，无项目或发行信息）, @0xZerah（个人meme KOL，发的是已上线pump.fun代币喊单与收费小群，非项目官号）, @TreasureHeroes（Solana链游项目，代币已于12-15 22:17上线并公布CA、预售已关闭，属已发币游戏）, @MossAI_Official（已上线运营的AI资产协议，Private Beta已开放且非极早期，属老项目）, @QuantumCats（已上线老NFT项目，非极早期，无新开盘）, @EkuboProtocol（已上线成熟DEX基础设施，非打新项目）, @PoiseFinance（已上线Beta产品，非极早期新开盘，且属perp/指数类）, @crypto_ninjas（新闻科普媒体号，非项目官号）, @plether_fi（已上线主网perp DEX，非极早期新开盘）, @Bitcoin_Punks_（已上线老NFT项目，非极早期）, @hamieverse（已上线TCG游戏IP项目，非极早期打新）, @interlinklabsbd（已发币$ITLG且TGE临近，属老项目挖矿号）, @bitcoinshroom（Bitcoin Ordinals 早期铭文老项目，系列早已发行并在 Magic Eden 交易，非极早期打新）, @Keepcaseapp（非加密项目：蓝光/4K 实体碟收藏 iPhone App 的等待名单，无代币、无 mint 与打新环节）, @PQabelian（量子抗性 Layer1 老项目，$ABEL 已在 MEXC、SuperEx 上线交易，不属极早期打新）, @MossAI（日语个人生活账号（1 粉、0 推），与项目无关，属同名误匹配）, @GIWA_by_Upbit（Upbit 旗下 GIWA L2 的基础设施官方号，主网尚未上线且自身不发新资产，基础设施不收）, @MeteoraEco（Meteora 生态资讯汇总号，成熟 launchpad 生态的数据播报，非极早期可参与项目）, @MaHaDi71Dm（个人 KOL 免费 mint/任务推广号，反复推广他人项目并带返佣链接，非项目官号）, @MantleNetwork（与加密 Mantle 撞名的 Arma 3 Altis Life 游戏社区服务器号，非打新项目）, @bittensor（该账号的 20 条推文全部为转推、没有原创内容，而且 Bittensor 主网和 $TAO 早已上线，属于成熟项目，不是极早期打新标的。）, @btc_quantum（该账号是纳斯达克上市公司 BTQ 旗下的后量子比特币网络，目前只有测试网，主网要等到 Q1 2027，没有公开的 mint 或预售可供参与，属于机构基础设施。）, @Tousifux（该账号是个人或 KOL 账号，简介显示其在 DEX 上交易，推文都在为 TapeOut 社区和 $BEM 做二创宣传，并非项目官方账号。）
- 404/失效 (2): @1, @https
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3020)：ufNext=2432, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['打新']
