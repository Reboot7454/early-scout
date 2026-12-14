# RESULT R2963

- 时间：2026-12-14 20:01 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 155（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 62）
- GetXAPI: balance_total 27.111 -> 26.937 | spendUsdEst≈0.1530
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": ["Digital humans (@SoulsClubInc)"], "le2hHits": []}
- ufCursor: 2699 -> 2749 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=112 nonNft=103 | keywordSentToDs=21 | nonKwSentToDs=10 (probed=63)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=1 | dsFallback=false
- docsSynced: true (candidates=389, bytes=2856268)

## 新收录 (1 张)

- traxkrdotfun｜TRAX｜@Traxkrdotfun｜台子/Meme｜focus:false｜links.x=https://x.com/Traxkrdotfun｜Elysium 上独立 launchpad，官号明确 TRAX 代币尚未发行并已接入 Montra 做市，属仍可参与的极早期发射台。

## 观察 / 拒绝

- watch (7): @Goatartonbsc（极早期新号但零推文、无官网、无任何官号预告，暂列观察。）, @Pawback_NFT（极早期新号，bio称Coming back to life on Solana，但零推文无官网，暂列观察。）, @Bruhersnft（极早期NFT新号，bio称Building the biggest IP on Ethereum，但仅2推无官网无预告，暂列观察。）, @GiwaCat_（GIWA 测试网首个猫 NFT，符合官号与极早期特征，但 5555/5555 已全部铸造完，当前无法参与。）, @SyndixHQ（GIWA Sepolia 测试网新闻付费项目，官号无 mint/预售/白名单预告，仅测试网运行。）, @boutletio（GIWA Sepolia 测试网内容网络，官号无 mint/预售/白名单预告，仅测试网功能演示。）, @hodlerstation（GIWA 测试网任务奖励平台，官号无 mint/预售/白名单预告，仅测试网任务与赠品活动。）
- reject (23): @stayliquidshow（加密访谈播客节目，非打新项目，无代币或发射计划。）, @tehcscreener（图表数据工具/基础设施，非极早期打新项目。）, @icnumbrs（ChatEVM Glyphs 已 minted out 并上线 OpenSea，非仍可参与的极早期项目。）, @bonnazhu（个人研究/顾问号，非项目官方号。）, @lulu70191243（Monad 生态负责人个人号，非项目官方号。）, @MoneyStack9（韩语内容创作者/KOL，非项目官方号。）, @isiain（个人开发者号，几乎无原创内容，非项目官方号。）, @NBcoin_Official（2015 年老号、676 条推文，主网、浏览器、钱包均已上线且正在挖矿，属已运行老项目，非极早期可参与。）, @magnofinance（多链兑换聚合器，产品已上线运营一年，属成熟交易工具而非极早期打新。）, @crypto_ninjas（5.7 万粉、7.6 万推的加密新闻媒体，仅做新闻科普解读，属媒体号不收录。）, @SnowBullCoin（$SNOWBULL 已在 pump.fun 上线并有 CA，属已发币；且推文夹杂 TON 钱包与推荐码等垃圾内容。）, @perptools（DEXTools 官方永续 DEX，产品已上线运行且持续做市推广，属成熟项目非极早期。）, @NoosProtocol（NOOS 代币已上线并有每日产出、销毁与 DEX 流动性调整，属已发币运行中的项目。）, @MintAura（2024 年起运营的免费 NFT mint 聚合平台，多次任务已被领取，属老平台非极早期新盘。）, @renaissCLTB（链上卡牌收藏协议已运营一周年、上线 Binance Wallet 且当期卡包已售罄，属成熟项目非极早期。）, @Deoksangi（GIWA 官方吉祥物 IP 号，非可参与打新项目，且无 mint/预售预告。）, @SuperWalk_（已上线运营多年的 Move-and-Earn 应用，非极早期项目。）, @ShortChall（已上线运营的短视频挑战奖励平台，非极早期打新项目。）, @CXInc_SocialFi（CreatorX 为已运营的 Web3 创作者经济平台，非极早期，无 mint 预告。）, @CelestiaOrg（账号已迁移至 @Celestia，无内容，非项目官号。）, @morenorisoft（韩国游戏工作室账号，内容为游戏开发，游戏类不收。）, @fairmint（Fairmint 为运营 8 年的股权上链基础设施公司，非极早期打新项目。）, @PawpularApp（该账号是 2014 年创建、已运营 13 年的宠物步行 Earn app，长期做 Spaces 和社区活动，属于已上线的老项目，并非极早期可参与的发行机会。）
- 404/失效 (1): @Maksae_GIWA
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R2964)：ufNext=2749, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['Elysium']
