# RESULT R2817

- 时间：2026-12-11 18:07 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 151（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 12.902 -> 12.753 | spendUsdEst≈0.1490
- smartFollow: {"calls": 18, "newHits": 1, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1633 -> 1683 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=42 nonNft=39 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=55)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=425, bytes=3202027)

## 新收录 (2 张)

- giwabyupbit｜GIWA launchpad｜@GIWABYUPBIT｜GIWA｜focus:false｜links.x=https://x.com/GIWABYUPBIT｜Upbit 的 L2 GIWA 上首个 pump 式公平发射台，官号活跃，主网未上线，极早期
- muchpad｜much｜@muchpad｜台子/Meme｜focus:false｜links.x=https://x.com/muchpad｜pre-launch 的 Solana×Dogecoin Doginal 发射台，官号发布预告视频 Coming soon，极早期仍可等待参与

## 观察 / 拒绝

- watch (0): 无
- reject (32): @jacek0x（$DEGEN 创始人个人号，yeetr.fun 是已运行的链上期权产品，无新代币发行或铸造入口。）, @MuseByMonday（艺术家兼创意总监个人号，Pharos 为美术/世界观项目，无代币、mint 或参与入口。）, @draper0x（创意工作室 MOM 联合创始人个人号，做 AI 短剧内容，与链上发行无关。）, @petertherock（Monad 生态数据分析 KOL，个人研究号，无项目发行与参与入口。）, @carolinwend（Pantessa 团队成员个人号，仅提 App coming soon，无代币、无 mint、无白名单入口。）, @dawidsnyders（Kamino 团队成员个人号，Kamino 为成熟 Solana 借贷协议，非极早期项目。）, @parkonchain（Cosmostation/MilkyWay 联合创始人个人号，日常碎片内容，无新项目发行。）, @0xbenito_（前 BNB Chain/Mantle/Nansen 成员的自由职业个人号，仅观点与推荐链接，无自有发行。）, @kartojal（Polymarket 开发者关系个人号，西班牙语 AI 硬件闲聊，无任何发行信息。）, @nick_pennie（Helius 联合创始人个人号，成熟基础设施团队，非极早期可参与项目。）, @Dogepay_DRC20（2023 年老项目，$DPAY DRC-20 代币与 dpaymarket 市场已上线运营，非早期打新）, @FireblocksHQ（机构级托管与基础设施巨头，非极早期打新项目）, @crypto_ninjas（加密新闻媒体号，非项目官方账号）, @AFSAFETY（美国空军安全中心政府账号，与加密无关（GO盘撞名误标））, @DuneFennec（0 推文、无简介、无网站的空号，无任何可参与或核实的信息）, @flarememecoins（Flare meme 币分析与持有核查工具号，是研究/科普工具而非打新项目）, @BitcoinPuppets（2022 年老牌 NFT 社区账号，非极早期新项目，且为社区号非项目方首发）, @DeVinci__Bot（Elysium/Solana 打新信号与扫描 bot，本身非可参与的打新项目，launchpad 仅 testnet）, @newonpolsia（平台用户公告聚合号，非项目官号，无打新标的）, @lakzonevn（第三方NFT mint日历聚合号，非项目官号）, @NoosProtocol（已发币上线、有主网排放与DEX池，非极早期）, @Qsantabald（已发币meme（$QSANTA已给CA），非打新阶段）, @medialane_io（已上线NFT市场/发射台，非极早期打新）, @robinmarketsxyz（V2已上线，产品成熟非极早期打新）, @Frogtoshi_（老项目Bitcoin Frogs创作者个人号，非新打新）, @Firelightfi（已上线运营的DeFi保险协议，非极早期打新）, @ConnorSullie（项目高管个人号，非项目官号）, @Bober_smart（AI内容创作者/推广号，非打新项目）, @gmharryyy（清华背景的 Tapeout 生态个人 builder/KOL 号，发的是生态词条卡与项目推介，非项目官号，按个人号不收。）, @BirchHill_io（已完成 400 万美元种子轮、官网与 Base 上 Morpho 金库均已上线的 RWA 信贷基础设施，非极早期打新，也无 mint/预售。）, @BOBBookofblob（$BOB 已在 ascendlaunch 与 pump.fun 发币上线并有合约地址，属已发币上线，按门槛不收。）, @SKY_UPz（纯游戏资讯/实况创作者，内容为 GTA6、Crimson Desert 等主机游戏新闻，与加密打新无关。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R2818)：ufNext=1683, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['GO盘']
