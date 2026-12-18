# RESULT R3146

- 时间：2026-12-18 16:29 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 136（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 132.847 -> 132.685 | spendUsdEst≈0.1340
- smartFollow: {"calls": 18, "newHits": 6, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2498 -> 2548 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=68 nonNft=64 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=40)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=436, bytes=2941207)

## 新收录 (5 张)

- boboboro-roboto｜BORO BORO RO BO TO｜@boboboro_roboto｜台子/Meme｜focus:false｜links.x=https://x.com/boboboro_roboto｜Discord #alpha-1 捕获的极早期官号（12-14 注册，仅 6 条推文、35 粉），无第三方干扰，按极早期官号收录。
- chip-in｜ChipIn｜@chip_in__｜打新｜focus:false｜links.x=https://x.com/chip_in__｜Discord #alpha-1 捕获的极早期项目官号（106 粉），官网 chip-in.exchange，定位 inference 与 compute 市场链上撮合，仍在早期建设，收录。
- usepolemev｜Pole｜@usepolemev｜Elysium 生态｜focus:false｜links.x=https://x.com/usepolemev｜Elysium上MEV快车道极早期官号，产品与文档已上线，仍可参与
- usepropium｜Propium｜@usepropium｜Elysium 生态｜focus:false｜links.x=https://x.com/usepropium｜Elysium 上 PropAMM 金库已上线并已发行 $PROP，官号 12-03 新建且开源 SDK、参加 Elysium Precompiles Hackathon，属极早期生态项目。
- vantadarkx｜Vanta｜@VantaDarkX｜Elysium 生态｜focus:false｜links.x=https://x.com/VantaDarkX｜Elysium 上后量子隐私项目，5 资产隐私池与 Ghost Margin 今日上线、已回购销毁并锁仓 dev 份额，官号 12-07 新建，属极早期生态部署。

## 观察 / 拒绝

- watch (6): @orisondev（官号与官网 orison.dev 存在，但 0 条推文、无任何预告或参与入口，暂列观察。）, @contrarian_hq（机器人研究实验室，官网有定位但官号 0 推文、无任何预告或参与入口）, @karlinlabs（科研自动化基础设施，官号 0 推文无预告，非加密原生，暂列观察）, @caliofun（命中基础设施/Marketplace 规则兜底转 watch | DS原判: Elysium 上极早期发射台，官号明确预告代币上线与 HyperCore 上市机制，仍可参与）, @OrdoLabs_（YC F26 实验室自动化公司，仅 1 条发布推文、无代币或参与入口，非加密原生，暂列观察）, @swarmiumio（命中基础设施/Marketplace 规则兜底转 watch | DS原判: Elysium上AI agent swarm基础设施极早期官号，已开源并参加黑客松，仍可参与）
- reject (23): @Crypto_Nerrd2（个人 KOL/喊单号，主号被封后的备份号，内容是发 pump.fun CA 和代币科普，不是项目官方号。）, @jareddk（Anthropic 联合创始人兼 CSO 的个人号，内容为生物研究进展，不是加密打新项目。）, @SkildAI（机器人公司官方号，内容是开源物理引擎 Steel 与博客研究，无代币、预售或打新要素。）, @FATMAN_crypto（个人交易 KOL 号，内容是晒买入 CA 和币价分析，不是项目官方号。）, @fiatovershadow（个人号，几乎全是转推，仅一条旧 pump 代币贴，不是项目官方号。）, @MazeOfGains（链上地牢游戏（已上线并迁移至 Ink），属于游戏项目，按规则不收。）, @SlaterHeil（个人号（KAST 增长负责人），个人观点和职业动态，不是项目官方号。）, @ULTILAND（已发币上线（$ARTX/$EVHP1/$POP 均在交易并做 LP 激励），属老项目非极早期）, @abliondotai（已发币 $ABLION 并持续回购销毁，属已上线项目非极早期）, @perptools（已上线运营的永续 DEX（Season 2 积分），非极早期打新）, @crypto_ninjas（新闻科普媒体号，非项目官号，不收录）, @Bound_Exchange（Beta 已上线（Hyperliquid 上 DM 申请早期访问），非极早期新发行）, @LayerZero_Labs（LayerZero 官方实体号，已发币 $ZRO，非极早期）, @crossfundxyz（跨链聚合器已上线并持续运营，属老项目非极早期打新）, @harmonixfi（Hyperliquid收益优化老项目，已发币运营，非极早期）, @caleb_banister（LayerZero联合创始人个人号，非项目官号）, @DogiDrc20（2023年已发币的DRC20老项目，非极早期）, @Numpayapp（Elysium支付应用已发币运营，非极早期）, @arilitan（前LayerZero高管个人号，非项目官号）, @unseendotmoney（Elysium隐私交易协议已发币并运营，非极早期）, @amiasmg（QED投资人个人号，非项目官号）, @QEDInvestors（2016 年老牌 fintech 风投机构，无代币发行与可参与打新入口，内容是宏观报告，非极早期一级机会。）, @Bakxys（LayerZero Labs CBO 的个人号，非项目官号，无新发行或可参与入口。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3147)：ufNext=2548, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['台子/Meme']
