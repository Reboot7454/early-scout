# RESULT R2923

- 时间：2026-12-14 00:02 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 135（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 34.421 -> 34.277 | spendUsdEst≈0.1330
- smartFollow: {"calls": 18, "newHits": 9, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 699 -> 749 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=51 nonNft=43 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=40)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=4 | dsFallback=false
- docsSynced: true (candidates=391, bytes=2847472)

## 新收录 (2 张)

- orbitforagents｜Orbit｜@OrbitForAgents｜打新｜focus:false｜links.x=https://x.com/OrbitForAgents｜极早期官号（tw37/fwing36）持续发布Beta开放与视频预告，仍可参与，符合极早期官号预告收录
- usepalantis｜Palantis｜@usepalantis｜打新｜focus:false｜links.x=https://x.com/usepalantis｜Elysium 主网已上线、官号持续发布产品与合约部署，属极早期可参与项目

## 观察 / 拒绝

- watch (2): @outrun_market（官号零原创仅转推，无任何自述预告，暂列观察）, @attesta_（GPU 验证基础设施，官号仅发产品规划无 mint/预售预告）
- reject (30): @gimbalexchange（$GMBL已发币上线并有交易量与销毁记录，属已上线项目非极早期打新）, @artemisai_erc（2023年老项目，$ATAI已发币运营，非极早期打新）, @lockstep_eth（2020年老项目，vault产品已上线运营，非极早期打新）, @quotemarkets（2022年老项目，产品已上线运营，非极早期打新）, @nazarius_amb（个人KOL号，做播客与期权科普，非项目官号）, @zkchesterton（个人号，讨论比特币密码学，非项目官号）, @HoodRichies（个人号，转发NFT项目动态，非项目官号）, @TelcoinTAO（Telcoin协会运营实体，老项目官方号，非极早期打新）, @lanceyyan（个人号，讨论AI对齐，非项目官号）, @MARASlipstream（MARA官方比特币交易提交服务，非打新项目，已上线运营）, @abliondotai（AI模型/聊天产品，无代币发行或打新预告，非加密打新）, @hamieverse（TCG卡牌游戏IP，已上线运营，非极早期打新）, @crypto_ninjas（加密新闻媒体号，纯资讯解读，非项目官号）, @Zeustrade_XYZ（Elysium上perp交易台，$ZEUS已发币上线，非极早期）, @drjingle（个人KOL号，讨论Ordinals/BTC，非项目官号）, @lab（音乐厂牌账号，与加密无关，撞名LAB）, @selfxyz（身份验证基础设施，已成熟运营服务2000万用户，非极早期打新）, @mincommgh（加纳矿业委员会官方监管机构，与加密无关）, @trade_nyx（Elysium上隐私DeFi协议，$NYX已发币上线交易，非极早期）, @newonpolsia（Polsia平台新用户公告聚合号，非项目官号，无打新参与点）, @CrawlScan_（代币扫描工具已发币上线，非极早期打新）, @staking（个人号零推文，无项目信息）, @PaprElysium（Elysium上perp产品已上线交易，非极早期打新）, @NoosProtocol（已发币运行中项目，非极早期）, @elyscope_ai（Elysium上AI扫描工具已发币上线，非极早期打新）, @ArcaIndex（Elysium上RWA指数产品已上线运行，非极早期打新）, @Sonar_Trade（自动化交易平台已上线运行，非极早期打新）, @unseendotmoney（隐私交易项目已发币上线并有治理，非极早期）, @Stonkscopeonely（$SS 已发币上线并有合约地址，属已上线老项目）, @runmothai（$MOTH 已发币并有持有者信用分发，属已上线项目）
- 404/失效 (2): @events, @nft
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R2924)：ufNext=749, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['Elysium']
