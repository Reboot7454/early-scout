# RESULT R3143

- 时间：2026-12-18 14:58 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 135（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 133.388 -> 133.236 | spendUsdEst≈0.1330
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2348 -> 2398 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=58 nonNft=56 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=39)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=429, bytes=2928564)

## 新收录 (6 张)

- blokkinft｜BLOKKI｜@BlokkiNft｜打新｜focus:false｜links.x=https://x.com/BlokkiNft｜官号极早期（10 推、95 关注）且 Blockon Robinhood Chain 的 GTD 免费 mint 名单开放、12-19 开盘，仍有参与方式
- apextradel4｜ApexL4Trade｜@ApexTradeL4｜台子/Meme｜focus:false｜links.x=https://x.com/ApexTradeL4｜官号 12-05 新建仅 1 推、4 关注，官方定位 Elysium L1 聪明钱交易终端并已报名 Elysium Precompiles 黑客松，极早期可参与
- gimbalmarket｜Gimbal Market｜@gimbalmarket｜台子/Meme｜focus:false｜links.x=https://x.com/gimbalmarket｜极早期Elysium项目，官号发布介绍视频并预告黑客松期间交付，仍可参与。
- imperium-pad｜Imperium｜@Imperium_pad｜台子/Meme｜focus:false｜links.x=https://x.com/Imperium_pad｜Elysium 生态极早期发射台官号（粉27、12-11 建号），官网 imperiumpad.com 已可发币，官号持续预告新功能，符合官推+极早期仍可参与两条门槛。
- kataretxyz｜Kataret｜@Kataretxyz｜台子/Meme｜focus:false｜links.x=https://x.com/Kataretxyz｜12-17 新建官号（粉6）官宣 Elysium 全链预测市场并已申请 Precompiles Hackathon，虽无 mint 钟点仍属极早期官号预告，收录。
- resolvedotcash｜Resolve｜@Resolvedotcash｜台子/Meme｜focus:false｜links.x=https://x.com/Resolvedotcash｜12-13 建号（粉83），resolve.cash 已在 Elysium 上线 HIP-4 outcome 市场并可实际交易，属极早期且仍可参与，收录。

## 观察 / 拒绝

- watch (6): @boboboro_roboto（极早期官号(6推/34粉)但时间线0条、无官网无定位，无法确认项目性质，暂列观察。）, @orisondev（有官网orison.dev但0推文、6粉，无任何预告或定位，暂列观察。）, @sentrylauncher（发射台产品但服务已暂停、无新开盘预告，暂列观察。）, @chip_in__（算力/推理市场平台，有官网但无明确开盘或参与预告，暂列观察。）, @caliofun（命中基础设施/Marketplace 规则兜底转 watch | DS原判: Elysium上极早期发射台，官号明确预告每个代币自带HyperCore上币基金，仍可参与。）, @Numpayapp（2025-07 建号、粉近 3000，App 已上线并已发完 25,000 美元奖励，非极早期阶段，暂列观察。）
- reject (22): @MazeOfGains（游戏项目(Maze of Gains/Onchain Heroes)，按规则游戏类不收。）, @SlaterHeil（个人号(KAST Head of Growth)，非项目官号，不收。）, @arney（个人号(Blockchain.com BD)，非项目官号，不收。）, @SouvToyDrive（慈善玩具募捐活动($TOYS已上线)，非打新项目，不收。）, @BitcoinCatHQ（$BITCAT 已在 Solana 上线交易，属已发币项目，不收。）, @GIFTYMemeCoin（$GIFTY 已在 pump.fun 上线交易的 meme，非极早期，不收。）, @abliondotai（$ABLION 已在 Elysium 上线，官号持续公布回购与销毁（累计烧 3.1 亿），属已发币上线，非打新机会）, @RamsesExchange（2022 年成立的老牌多链 DEX，Epoch 56 正常结算，非极早期项目）, @perptools（DEXTools 官方永续 DEX，Season 2 活动进行中且已上 LayerZero Atlas，属老项目）, @aegisseal（$AEGIS 已在 Elysium 上线并运行回购销毁引擎（已烧 61.7 万枚），属已发币上线）, @crypto_ninjas（加密新闻媒体号，只发新闻与研报解读，非项目官方发行方）, @flarememecoins（Flare 生态数据与科普追踪号，内容是 FXRP 资金流数据整理，无首发或参与入口）, @contrarian_hq（机器人研究实验室（仿真资产与训练环境），无推文、无代币与任何参与路径，非加密打新）, @ApyPulsePro（DeFi 收益数据与分析号，推文为稳定币、Hyperliquid 数据科普，无打新机会）, @DogiDrc20（2023年已发币的DRC20老项目，非极早期，不收录。）, @karlinlabs（科学实验自动化基础设施，非加密打新项目，且无任何推文。）, @Bound_Exchange（Beta已上线运行中的交易产品，非极早期未开盘项目。）, @OrdoLabs_（湿实验室自动化AI公司，非加密项目。）, @DiogenesElysium（已发币并运行中的预测市场平台，非极早期未开盘项目。）, @harmonixfi（2023年成立、已上线运行的收益优化协议，非极早期。）, @HillElysium（已发币$HILL并Beta上线的社交交易终端，非极早期未开盘项目。）, @Hush_P00L（已发币并运行中的密封订单产品，非极早期未开盘项目。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3144)：ufNext=2398, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['Elysium']
