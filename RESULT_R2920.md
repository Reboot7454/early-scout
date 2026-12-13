# RESULT R2920

- 时间：2026-12-13 22:46 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 135（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 2、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 34.89 -> 34.749 | spendUsdEst≈0.1330
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 549 -> 599 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=70 nonNft=61 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=40)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=390, bytes=2848095)

## 新收录 (1 张)

- unigamev4｜uGAME｜@unigamev4｜打新｜focus:false｜links.x=https://x.com/unigamev4｜极早期官号（tw=4）Uniswap v4 hook 单代币链上游戏，官号定档开盘且现仍可参与。

## 观察 / 拒绝

- watch (1): @outrun_market（官号零原创推文仅转推，无法确认任何预告）
- reject (32): @JetJadeja（创始人个人号，tiny.xyz 为交易终端/交易所 beta，无代币首发或铸造。）, @HoodRichies（KOL/抽奖号，仅转发宣传他人 perpsonx NFT，非项目官方。）, @TelcoinTAO（Telcoin 协会运营实体，老项目，仅会议与科普更新。）, @lanceyyan（个人 AI 研究者号，讨论对齐安全，非项目官号。）, @Temi_eo（个人摄影/NFT 号，抽奖与转发他人项目，无官号首发。）, @edeyow（个人建设者号，ZyperLabs/NFT 铸造评论，无自身首发。）, @dquinton__（个人号，注意力经济/段子为主，无项目首发。）, @Hassan_NY（Coinbase 新加坡员工个人号，机构动态，非新项目官号。）, @0xTaker（个人做市商号，仅 1 条原创谈 Metric，无自身项目。）, @abliondotai（AI模型产品官号，无代币/打新预告，非打新标的）, @runmothai（隐私AI产品官号，无打新/mint预告，非打新标的）, @Albertardira_（个人KOL号，仅推广GIWA测试网项目，非项目官号）, @hamieverse（已上线TCG游戏IP，非极早期打新，游戏类不收）, @USDDecentralize（已上线稳定币USDD，老项目非极早期）, @Zeustrade_XYZ（$ZEUS已发币上线，非极早期）, @crypto_ninjas（新闻媒体号，纯资讯解读，非项目官号）, @attesta_（GPU算力验证基础设施，无打新/mint预告，基础设施不收）, @caleb_banister（LayerZero联创个人号，非项目官号）, @selfxyz（已成熟身份基础设施项目，非极早期打新）, @MynerBtcMining（代币 MBTC 已在 Solana/Raydium 上线流通，非极早期）, @trade_nyx（$NYX 已在 Montra 上线交易，Phase one 已完成，非极早期）, @zolva（日语个人生活号，非加密项目）, @arilitan（个人号，前 LayerZero 高管，无自有项目预告）, @SaxAi_io（已运营手机挖矿项目，$SXX 挖矿活跃流通，非极早期）, @CrawlScan_（$CrawlScan 代币已上线流通，工具已运营，非极早期）, @StaxFinance（$STAX 已上线 Bitget 钱包并空投发放，非极早期）, @PaprElysium（Elysium 永续合约台，已上线大额成交，永续类硬排除）, @elyt（个人艺术家账号，非加密项目）, @amiasmg（QED 合伙人的个人账号，只发布金融科技和 AI 观点，既没有项目官方预告，也没有任何可参与的打新动作。）, @drjingle（理大讲师的 KOL 观点号，主要讨论 Ordinals、BTC 与 Canton，没有官方 mint 或可参与的早期项目预告。）, @elyscope_ai（$ESCOPE 已上线交易，并有回购销毁记录，属于已发币项目，不是仍处于极早期、可参与的新项目。）, @QEDInvestors（QED 是 fintech 风投机构的官方号，只发布行业报告和播客，不涉及任何打新行为。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R2921)：ufNext=599, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['挖矿']
