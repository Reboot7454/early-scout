# RESULT R3006

- 时间：2026-12-15 17:59 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 136（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 3、五核心栏 KW 4、Mentions 4 + 候选复核 62）
- GetXAPI: balance_total 16.513 -> 16.33 | spendUsdEst≈0.1340
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1732 -> 1782 (kept=50)
- laneReads: {"LayerZero": false, "Tape/电路": true, "GIWA": true, "DogeEVM": false, "BTC": false, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": false, "kwCore_GO盘": true, "kwCore_Elysium": false}
- keywordPromoted=35 nonNft=33 | keywordSentToDs=24 | nonKwSentToDs=7 (probed=52)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=1 | dsFallback=false
- docsSynced: true (candidates=380, bytes=2816115)

## 新收录 (1 张)

- cookrfun｜Cookr｜@Cookrfun｜台子/Meme｜focus:false｜links.x=https://x.com/Cookrfun｜官号 2026-12-12 新建的极早期 clanker V5 发射台，已可发币参与且无钟点限制

## 观察 / 拒绝

- watch (3): @valuedotmarket（2026-12-14 新建空号，0 推文、无简介无官网，官号尚未发布任何预告，暂列观察待其首次发声。）, @abitzamines（BloxBroker 创始人个人号，正推广数日后的 mint 且社区分配已开放，但项目官号为 @Bloxbroker，本条非官方号，暂列观察。）, @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: DogeOS 官方背书的早期发射台 PAWUP，官号已发产品视频与官网并称「going online soon」，Chikyū 测试网仍可参与。）
- reject (27): @0xpips_（个人交易/NFT 爱好者号，10 条时间线全为转推、0 条原创，无任何项目官号预告。）, @nova_popstar（瑞典音乐人个人号，歌曲已通过 pump.fun 代币融资（币已发行），非未发币的早期打新。）, @havelaw11（韩语交易/空投 KOL 个人号，约 3 万条推文，内容是行情与新闻搬运，无项目官号预告。）, @adam__xyz（AI 创业公司 ghost 创始人个人号，属 AI 非加密项目，无代币或打新信号。）, @explabsai（YC S26 的 AI 网关公司，付费产品已上线运营，属 AI 基础设施而非加密打新项目。）, @LayerZero_Labs（LayerZero 已发币（ZRO）且 ATLAS/Zero 已上线，属成熟老项目，本条仅为持仓增持公告。）, @hammerminer（BTC/DOGE/LTC 矿机硬件厂商，H15 固件与 BC08 已在售出货，无代币或早期打新参与。）, @Lyno_Agent（已发币 $LYN0 并上线运行，属已上线产品而非极早期打新。）, @DiscoveryAlert（ASX 矿业股票资讯订阅媒体，非加密打新项目。）, @caleb_banister（LayerZero 联创个人号，非项目官号。）, @NEMO_AI_HUB（已发币并运行挖矿/质押生态的老项目，非极早期。）, @arilitan（前 LayerZero COO 个人号，非项目官号。）, @PinkBrains_io（DeFi 内容创作/研究媒体号，非打新项目。）, @amiasmg（QED 投资人个人号，非项目官号。）, @QEDInvestors（传统 fintech 风投机构号，非加密打新项目。）, @Bakxys（LayerZero CBO 个人号，非项目官号。）, @blakecduncan（Alchemy 工程师个人号，非项目官号。）, @LoopScale（已成熟运营一年以上的 Solana 借贷协议，非极早期且无新发行或参与窗口）, @HalseyHuth（PayBox 创始人个人号，非项目官方号，无发行或参与入口）, @PayBox（AI Agent 钱包支付产品已上线多端、规模成熟，非极早期且无打新动作）, @omniriskio（加密风险情报类基础设施产品，无代币发行与可参与机制，且近期停更）, @ryanzarick（LayerZero Labs CTO 个人号，ATLAS 与 Zero 已上线，非极早期新机会）, @OrdDropz（已长期运营的 Ordinals 发射台与市场，非极早期，自身无新铸造钟点）, @SteakhouseFi（机构级稳定币资管与金库服务，老项目无发行，非打新标的）, @reservoir_xyz（DeFi 金库收益产品已运行数月、TVL 数千万，非极早期且无发行）, @HandlesLink（已上线的 handle 收款支付基础设施，非打新项目，无发行或参与窗口）, @MiamiNightsDEV（该账号是 Miami Nights 创始人的个人号，并非项目官方推特，按规则个人号不收录。）
- 404/失效 (1): @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3007)：ufNext=1782, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['台子/Meme']
