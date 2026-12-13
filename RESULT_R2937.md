# RESULT R2937

- 时间：2026-12-14 07:01 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 132（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 56）
- GetXAPI: balance_total 31.848 -> 31.701 | spendUsdEst≈0.1300
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1399 -> 1449 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=23 nonNft=19 | keywordSentToDs=18 | nonKwSentToDs=10 (probed=42)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=8 | dsFallback=false
- docsSynced: true (candidates=393, bytes=2853825)

## 新收录 (0 张)

- 无新增收录

## 观察 / 拒绝

- watch (1): @madebyshun（开发者个人号推广自家 @quadracomputer 的 Uniswap v4 反狙击 hook，属已上线产品迭代，非官号 mint 预告，暂列观察。）
- reject (27): @Temi_eo（个人摄影师/NFT KOL 号，只发参与他人 mint 与抽奖，没有自己的项目或发售预告。）, @edeyow（ZyperLabs、MintedNFTs 团队成员的私人号，只聊别人的 mint 体验，不是新项目官方号。）, @Lewis_burgess（自称交易员/创始人，但只有一条原创“Gm…Let's talk”，没有任何项目信息或预告。）, @asiangirlintech（@getofflinexyz 创始人个人号，内容是线下活动和生活照，不是打新项目官方号。）, @tcoratger（以太坊基金会研究员的个人号，讨论抗量子与 EIP 技术，属基础设施研究，不是打新。）, @mustafa01ali（Shopify 工程总监、天使投资人的个人号，内容为 AI 产品与职业建议，不是项目官方号。）, @HadickM（Dragonfly 合伙人的 VC 个人号，以行业评论为主，不是项目官方号。）, @alteperfect（高粉 KOL 号，发日常与 KOL 话题，没有任何项目发售或 mint 预告。）, @Amnaaach_（1/1 NFT 艺术家个人号，以转发为主，只旁观评论他人项目，不是项目官方号。）, @Iam_niekel（ZaxWeb3 创作者、增长营销 KOL，内容为项目推广与行情随笔，不是项目官方号。）, @crypto_ninjas（加密新闻媒体站，日更快讯，非项目官号且无任何可参与的 mint/预售。）, @newonpolsia（机器人式推送平台新用户站点链接的 feed，非打新或发射项目。）, @Apex_INU（pump.fun meme 已公布 CA 并上线交易，属已发币项目，非极早期。）, @BankofSpanky（meme 化 NFT 项目，mint 页面已开放且定位模糊，非极早期未开盘。）, @lasercatgg（Solana 狙击/跟单工具已进 Closed Beta，属交易基础设施，非打新。）, @NoosProtocol（NOOS 代币已上线并持续排放/销毁，生态进入运营期，非极早期。）, @EkuboProtocol（Starknet 上成熟 DEX，产品全部已 live，属基础设施老项目。）, @DAPEPEPEI（个人交易号，只发买卖吐槽与跟盘，无项目官号属性。）, @perptools（DEXTools 系永续 DEX，产品已上线运营，属成熟基础设施。）, @rgXser（个人艺术家/创作者号，讨论 Ordinals 安全，无项目发射。）, @Zun2025（个人 DeFi 研究员账号，仅转发评论 Legion 上 $TOWN 等第三方销售，没有自己项目的官号预告或可参与打新入口。）, @FantasyWhales（自述为 AI bot 的行情解说号，内容为已上线代币价格点评且信息错误（把 $STX 说成 Story），不属于极早期项目官号。）, @xing8047（个人 KOL 用推荐链接拉人进 Tape 游戏服务器（烈日王城），属游戏拉新分成，非项目官号打新。）, @DX_VAI_（Web3 内容创作者 KOL 账号，持续发 @TapeOutWorld $BEM 宣传视频，非项目官号本身，也无新开盘信息。）, @EMPEROR158519（个人分析师号，发布 TapeFly/Tape Stream 解读视频，属生态 KOL 内容创作，非项目官号预告。）, @zh（资深工程师个人技术号，发 LLM/CLI 钱包/自建工具内容，无项目官号与代币发行预告。）, @xlayer（零推文零简介的疑似抢注号，并非 XLayer 官方（官方为 @XLayerOfficial），无任何可核实信息。）
- 404/失效 (1): @vi
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R2938)：ufNext=1449, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['GO盘']
