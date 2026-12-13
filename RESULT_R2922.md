# RESULT R2922

- 时间：2026-12-13 23:31 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 141（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 34.586 -> 34.435 | spendUsdEst≈0.1390
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 649 -> 699 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=71 nonNft=61 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=46)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=391, bytes=2848790)

## 新收录 (2 张)

- quartzvault｜Quartz｜@quartzvault｜挖矿｜focus:false｜links.x=https://x.com/quartzvault｜后量子 PoW L1 官号，建立仅3天、49 粉，测试网与浏览器挖矿均可参与，属极早期可参与项目。
- postagevault｜The Postage Vault｜@PostageVault｜打新｜focus:false｜links.x=https://x.com/PostageVault｜项目官号自述 7,063 枚 1840–1945 年历史邮票将以 Shielded Ordinals 形式在 Ord Dropz 发行，并预告“Soon”，属于极早期且仍可参与的官号预告。

## 观察 / 拒绝

- watch (3): @trade_nyx（命中基础设施/Marketplace 规则兜底转 watch | DS原判: Elysium 上隐私 DeFi 协议官号，已发预告视频并开启 Season 01 活动，仍处极早期可参与）, @outrun_market（官号零原创仅转推，无自身预告，暂列观察）, @ArcaIndex（官号极早期且在 Elysium 部署了 RWA 指数金库，但 $ARCA 代币与产品已上线流通，无新的铸造或开盘事件，因此暂列观察。）
- reject (29): @JetJadeja（个人号，为 tiny.xyz 交易应用做推广，非项目官号且非打新代币首发）, @HoodRichies（个人/KOL号，转发推广 @perpsonx NFT，非项目官号且非极早期代币打新）, @TelcoinTAO（Telcoin Association 官网成熟老项目，非极早期，无打新参与入口）, @lanceyyan（个人号，AI 对齐与安全讨论，无项目代币打新）, @Temi_eo（摄影师个人号，转发参与他人NFT项目，非自有极早期打新官号）, @edeyow（个人号，宣传自有 ZyperLabs 生态铸造，非独立极早期打新官号）, @Hassan_NY（Coinbase 新加披员工个人号，公司动态，无打新）, @0xTaker（个人号，做市与 Metric 评论，非项目官号且无打新）, @deLeyritzluc（Re7 投资人个人号，AI/社交基金话题，非项目官号无打新）, @CocoraEth（Offchain/Arbitrum 员工个人号，行情与项目评论，非打新官号）, @abliondotai（AI 模型/编程产品，无代币与任何发售或参与机制，不属打新标的。）, @hamieverse（TCG 游戏 IP 自 2024 年起已上线运营并办赛事，非极早期且无新发售入口。）, @mincommgh（加纳矿业监管政府机构官号，与加密打新完全无关。）, @crypto_ninjas（加密资讯媒体号，只做 CAS20 等标准的新闻解读，按规则明确不收。）, @Zeustrade_XYZ（Elysium 上的 perp 永续台，$ZEUS 已发币上线，按 perp 类硬排除规则不收。）, @caleb_banister（LayerZero 联合创始人个人号，非项目官方账号，按规则不收个人号。）, @lab（唱片厂牌 LAB Records 官号，与加密无关，此前 GIWA 标注属误挂。）, @selfxyz（身份与人类证明基础设施，产品已大规模商用且无代币发售，按基础设施规则不收。）, @MynerBtcMining（MBTC 已在 Raydium 交易且靠复制粘贴刷屏营销，非极早期打新且风险极高。）, @arilitan（个人号，前 LayerZero COO，无项目打新预告）, @CrawlScan_（代币扫描工具已发币上线，非打新项目）, @staking（个人号无内容无项目）, @PaprElysium（Elysium 上 perp 产品已上线发币，非极早期打新）, @amiasmg（个人号，QED 合伙人，无项目打新预告）, @drjingle（KOL/讲师个人号，Ordinals 讨论，非项目官号）, @elyscope_ai（Elysium 上 AI 扫描 agent 已发币上线，非极早期打新）, @QEDInvestors（风投机构号，非打新项目）, @Bakxys（LayerZero Labs 高管个人账号，是个人号而非项目官号，也没有打新事件。）, @Sonar_Trade（自动化交易策略工具已上线运营，是已成熟产品，不是极早期、仍可参与的发行项目。）
- 404/失效 (2): @events, @nft
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R2923)：ufNext=699, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['GO盘']
