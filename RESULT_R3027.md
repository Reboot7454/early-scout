# RESULT R3027

- 时间：2026-12-16 04:29 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 144（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 5、五核心栏 KW 6、Mentions 3 + 候选复核 68）
- GetXAPI: balance_total 11.972 -> 11.814 | spendUsdEst≈0.1420
- smartFollow: {"calls": 18, "newHits": 15, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2782 -> 2832 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": false, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=66 nonNft=61 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=54)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=stop) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=4 | dsFallback=false
- docsSynced: true (candidates=401, bytes=2848286)

## 新收录 (1 张)

- thelastblock｜THE LAST BLOCK｜@TheLastBlock_｜打新｜focus:false｜links.x=https://x.com/TheLastBlock_｜官号明确STEALTH MINT/MINT SOON，3,333件NFT，Robinhood Chain，极早期可参与

## 观察 / 拒绝

- watch (1): @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 极早期官号（tw=16、fwing=13），DogeOS上可编程代币发射台，官号发预告视频称即将上线，仍可参与）
- reject (32): @ibmcrypt_sol（GameFi 剪辑/内容创作者 KOL 号，非项目官方号，无 mint/打新标的。）, @_b33ts（Coinbase/Uniswap 从业者个人号，仅生活/观点推文，非项目官号。）, @CyberRektruck（韩语 KOL 分析号，点评 Four.meme 等，非项目官方号，无自身打新。）, @CryptoNataNata（Kraken 生态个人 KOL/大使，AI 与生活向推文，非项目官方号。）, @0xTangle（Hyperliquid 生态个人 BD/市场号，非项目官方号，无打新标的。）, @chrispark（前 X 开发者平台负责人个人号，称在 @Foil 但本号为个人推特，非项目官号。）, @0xEgas（Midclass Capital 个人 degen 号，谈 nova.markets 等，非项目官方号。）, @morfimarkets（观点市场 App 已正式上线运营（含 iOS/Google 应用），非极早期、非打新/开盘标的。）, @0xFacet（Ethereum Rollup 基础设施项目，非打新标的，无代币发行/开盘信息。）, @dumbnamenumbers（Facet 联合创始人 Tom Lehman 个人号，非项目官方号。）, @realfi_co（已上线稳定币产品（USDrf/sUSDrf，市值$3.2M），非极早期打新，属已发币老项目）, @EkuboProtocol（Starknet上已上线成熟AMM协议，非极早期打新）, @crypto_ninjas（新闻研究媒体号，非项目官号，不收录）, @vesuxyz（Starknet上已上线借贷协议，且曾发生oracle事故，非极早期）, @hollows_nft（NFT已mint完成（各阶段已结束），非仍可参与的极早期项目）, @flarememecoins（Flare链上meme币数据追踪/科普号，非发射台或代币首发项目）, @trovesfi（Starknet上已上线DeFi收益策略协议，且曾遭8.6BTC漏洞攻击，非极早期）, @OranguNation（个人创作者NFT/音乐作品号，非项目发射或打新标的）, @InsulaWorld（已发币$INSULA并上线Robinhood链，属已发币项目，非极早期）, @ereborbank（已运营的美国持牌银行，非极早期打新项目）, @keepitKrocco（纯meme图片/视频日常号，无任何mint或上线预告）, @QuantumCats（已上线老NFT项目，仅持有者活动与转推）, @hamieverse（已上线TCG游戏IP，赛事与周边活动，非打新）, @Bitcoin_Punks_（已上线老Ordinals合集，仅二级市场动态）, @bitcoinshroom（已上线老Ordinals项目，仅铭文展示）, @TomatooKingdom（已上线多链NFT/周边项目，仅销售推广）, @baltexio（已上线隐私跨链swap产品，非打新）, @CryptoWax_NxS（行情日报与NFT周边销售号，非极早期打新）, @SOTERIALABS2025（Robinhood Chain 上的 agentic vault 流动性管理产品，已公测上线，属基础设施/DeFi 工具，非极早期打新。）, @perptools（DEXTools 官方永续 DEX，已上线 LayerZero ATLAS，属成熟基础设施/交易台，非极早期。）, @MaHaDi71Dm（个人 KOL 号，转发免费 mint 信息与行情分析，非项目官方号。）, @upochtech（Robinhood Chain 上 agent checkpoint/恢复基础设施，已发币并有 CA，属已上线基础设施，非极早期打新。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3028)：ufNext=2832, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['GO盘']
