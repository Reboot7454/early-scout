# RESULT R2929

- 时间：2026-12-14 03:01 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 142（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 60）
- GetXAPI: balance_total 33.245 -> 33.091 | spendUsdEst≈0.1400
- smartFollow: {"calls": 18, "newHits": 20, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 999 -> 1049 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=26 nonNft=20 | keywordSentToDs=20 | nonKwSentToDs=10 (probed=50)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 | dsFallback=false
- docsSynced: true (candidates=391, bytes=2849128)

## 新收录 (4 张)

- hyperpricex｜Hyperprice｜@HyperpriceX｜台子/Meme｜focus:false｜links.x=https://x.com/HyperpriceX｜官方交易台子官号，perps「即将上线」并开放waitlist早鸟，极早期仍可参与
- issuefi｜Issue｜@issuefi｜GIWA｜focus:false｜links.x=https://x.com/issuefi｜Upbit GIWA 生态发射台，官号仅1推视频预告 Soon on GIWA，极早期仍可参与。
- themazeos｜TheMaze｜@TheMazeOS｜DogeEVM｜focus:false｜links.x=https://x.com/TheMazeOS｜DogeOS 上极早期迷宫赛车游戏，testnet 可参与且有 720 DOGE giveaway 进行中。
- richard-buildai｜Richard_buildAI｜@Richard_buildai｜Tape/电路｜focus:false｜links.x=https://x.com/Richard_buildai｜TapeFly（tapefly.xyz）开发者，TapeOut 电路孵化器极早期且发技术预告奖励 KOL。

## 观察 / 拒绝

- watch (0): 无
- reject (26): @organ_danny（Circle个人号、x402合著者，非项目官号，无打新）, @zorkary（Dragonfly人才总监个人号，猎头/生活内容，非项目）, @matto__matto（艺术家个人号，Material Protocol Arts创作非打新）, @j_mart（前Coinbase个人号，宏观/AI评论，无项目）, @asiangirlintech（个人号，线下活动/生活分享，无打新）, @tcoratger（以太坊基金会研究员个人号，技术科普无打新）, @DistributedMarz（个人开发者号，TEE表单后端自建，非项目官号、无打新）, @mustafa01ali（Shopify工程总监个人号，工具/生活分享无打新）, @HadickM（Dragonfly合伙人个人号，行业评论无打新）, @alteperfect（加密KOL个人号，NFT/行情内容，无官号项目打新）, @crypto_ninjas（新闻/研究媒体号，非项目官方打新号，CAS20仅为标准解读新闻）, @ajey_eth（个人号，且其Nyraa.xyz交易App已上线运行，非极早期）, @newonpolsia（自动化刷屏号，发布大量无关SaaS产品文案，非加密打新项目）, @NoosProtocol（NOOS代币已上线并运行燃烧/挖矿机制，非极早期）, @EkuboProtocol（Starknet AMM基础设施已长期上线，属基础设施非打新）, @pecunfinance（$PEN代币已带合约地址上线交易，非极早期）, @rgXser（个人艺术家账号，讨论链上艺术，非项目打新官号）, @Zun2025（个人DeFi研究/安全分析号，无早期打新项目）, @FiLnice8（个人KOL/矿工号，推广既有$ORE挖矿与OREDojo，非新项目官号）, @perptools（DEXTools 旗下已成熟运营的 perp DEX，非极早期打新。）, @Hammadbtc（个人艺术家号，Pressmarks 免费 mint 已 sold out，不可参与。）, @xing8047（个人 KOL 号，推广 tapeout 游戏联盟招募，非项目官号。）, @DX_VAI_（Web3 KOL 接单推广 TapeOut，非项目官号。）, @EMPEROR158519（自称 Crypto Analyst 的个人号，推广 TapeOut/TapeFly，非项目官号。）, @zh（个人软件工程师号，无项目发行预告。）, @xlayer（空号，0 推文无任何内容或预告。）
- 404/失效 (1): @vi
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R2930)：ufNext=1049, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['打新']
