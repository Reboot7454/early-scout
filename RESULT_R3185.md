# RESULT R3185

- 时间：2026-12-19 11:59 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 119（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 5、五核心栏 KW 4、Mentions 4 + 候选复核 52）
- GetXAPI: balance_total 130.164 -> 130.033 | spendUsdEst≈0.1170
- smartFollow: {"calls": 18, "newHits": 1, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1331 -> 1381 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": false, "kwCore_打新": true, "kwCore_挖矿": false, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": false, "kwCore_Elysium": true}
- keywordPromoted=33 nonNft=29 | keywordSentToDs=16 | nonKwSentToDs=10 (probed=49)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=6 | dsFallback=false
- docsSynced: true (candidates=427, bytes=2949062)

## 新收录 (2 张)

- liquidframexyz｜liquid frame｜@liquidframexyz｜打新｜focus:false｜links.x=https://x.com/liquidframexyz｜官号12-18新建、仅1条预告视频，宣布在Robinhood Chain做Uniswap v3集中流动性管理并带官网，属极早期官号预告。
- limenxy-z｜Limen｜@Limenxy_z｜打新｜focus:false｜links.x=https://x.com/Limenxy_z｜12-18新建官号仅4推，宣布AI agent受控跨链执行产品并$LMN于12-19经Pons在Robinhood Chain首发，极早期仍可参与。

## 观察 / 拒绝

- watch (0): 无
- reject (24): @nova_popstar（独立音乐人个人号，仅发布歌曲与 Spotify/Apple 链接，无任何加密或链上发行要素。）, @just_zazi（个人高频活跃号，仅转发并申请第三方 @whalespaint 免费 mint 白名单，非项目官号。）, @MisterMilard（个人 NFT 玩家号，晒 GTD/FCFS 铸造体验，无自有项目或独立发行。）, @KurtG（Ink 生态个人建设者账号，发言为个人观点，无项目发行或可参与入口。）, @nft_mint_speed（以太坊 NFT mint 追踪机器人或媒体号，只播报他人项目，本身非发行方。）, @kus_inaa（NFT 收藏者兼 Space 主持的个人号，仅推广第三方 Nylum、NoodleFi 项目。）, @cruelhandeth（Ink 基金会创始人个人号，自述观点不代表机构，内容为第三方销售解说，非新发行官号。）, @blitzkrieg1999（个人 NFT、Kaspa 玩家号，绝大多数为转推，只参与第三方白名单。）, @georgie_healy（AI 播客主持人个人号，内容为访谈与 AI 话题，非加密项目且无发行要素。）, @justmazer（a16z speedrun 人才招聘负责人个人号，内容为招聘与职场，无加密项目发行。）, @perptools（DEXTools 官方永续 DEX，产品与 Season 2 积分均已上线运行，属成熟已上线项目，非极早期未开盘。）, @Irregularheadss（NFT 公售与免费 mint 已于 9 月结束并全量 reveal，当前仅有「soon」式更新，不再可参与。）, @Sei（简介明确写 Not Crypto related，44 粉、0 条原创仅转推，非加密项目官号。）, @khoa_twt（个人 KOL/链上研究员账号，分享项目分析而非项目官方推特。）, @RamsesExchange（2022 年创建的老牌多链 DEX 基础设施，代币与流动性产品长期运行，非极早期。）, @IxsFinance（$IXS 已发币上线、TVL 超 1 亿美元，当前是 12-21 截止的代币迁移而非新首发。）, @hypecasinocc（$HYPEC 已于 12-19 公布合约并上线、游戏与锁仓同步开跑，属已发币上线，不是未开盘早期窗口。）, @inscribenow_io（2023 年起运营的 OG Ordinals 发射台，多次免费 mint 与项目上线，非极早期。）, @szdsggszdsgg（个人中文行情/KOL 账号，争论 BTC 与 Bem Holder 观点，非项目官方推特。）, @thornedking（个人角色扮演/文学风格账号，无项目定位、无 mint 或预售信息，官网为可疑乱码域名。）, @0xstormx（个人KOL/Mod号，只发TapeOut与TapeBank科普宣传，非项目官号，也未提首发或参与入口。）, @xing8047（个人号，推文为TapeOut Space链接与游戏拉新返佣推广，非项目官方账号。）, @EMPEROR158519（个人分析师KOL号，内容为TapeOut社区宣传与文章，非项目官方账号。）, @TelcoinTAO（Telcoin 为老项目，TEL已流通且主网已向公众开放，属已发币上线，非极早期可参与打新。）
- 404/失效 (2): @Blitz_NFTs, @MoneroChanNFT
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3186)：ufNext=1381, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['挖矿']
