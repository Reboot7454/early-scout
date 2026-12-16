# RESULT R3059

- 时间：2026-12-16 20:59 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 153（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 54）
- GetXAPI: balance_total 149.183 -> 149.012 | spendUsdEst≈0.1510
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1265 -> 1315 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=61 nonNft=55 | keywordSentToDs=22 | nonKwSentToDs=5 (probed=66)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=stop) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=7 | dsFallback=false
- docsSynced: true (candidates=410, bytes=2870139)

## 新收录 (2 张)

- useoffcurve｜offcurve｜@useoffcurve｜打新｜focus:false｜links.x=https://x.com/useoffcurve｜今天刚注册的极早期官号，有独立官网，并发布带图公告称 Solana 主网程序已冻结、升级密钥已销毁，项目已可实际参与。
- mmaraid｜MMAraid DAO｜@MMAraid｜台子/Meme｜focus:false｜links.x=https://x.com/MMAraid｜官号持续发布 Robinhood Chain 等早期项目的免费 mint 与白名单抽奖活动，Discord 抽奖正在进行，仍可参与。

## 观察 / 拒绝

- watch (4): @metastreamsio（新号定位为链上金融可编程层属基础设施，官号 0 推文，无任何官方预告或参与路径，未建卡。）, @MetaDAOProject（托管项目 Folio 募资进行中（至 12/18 11am PT）；但平台为已发币老牌 Solana 募资台，非本轮极早期项目，先观察。）, @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: DogeOS 背书的极早期发行台官号（tw25/fwing15），社区已开放、仍可参与。）, @RainBridge_X（官号仅 7 推、极早期，但仅测试网演示、无明确可参与 mint/预售入口）
- reject (21): @smolemaru（这是已有 $zaibatsu 与 NFT 作品的成熟艺术家个人号，仅泛泛提到想在 Ink 上做新东西，没有可参与的打新动作。）, @yfazar22（这是个人生活与创作账号，内容是印尼语短视频、ChatGPT 赠品等，与加密打新无关。）, @linsajiao（这是天使投资人的个人吐槽号，内容为时事与生活评论，无项目发行或可参与动作。）, @Jeissca_M（这是金融业个人 KOL 号，内容为生活与转发，没有项目官方发行或参与入口。）, @crypto_ninjas（这是加密新闻媒体号，内容是对 CAS20 等标准和行业新闻的解读，按规则不收纯新闻媒体号。）, @CamilaQuirinoMH（这是中文 AI/Web3 内容博主个人号，内容包含教程、影视与技术解读，没有自身项目发行。）, @InterLinkDropsX（内容为多项目挖矿对比/推广合集（Pi、KYN、Quantum 等），系内容推广号而非项目官号。）, @Dog_Planet_ERC（2021 年起始的老项目，DPC/DPS 代币已在 Base 运行且需持仓 10 万 DP，非极早期。）, @Tapekoala（TapeOut 生态个人 Builder 号，仅讨论 BEM/TapeTape，非项目官方新卡。）, @nomorelabs（2023 年成立的艺术团体，新系列 Comrades of the Hood 已推迟到明年，非极早期且当前不可参与。）, @gmharryyy（个人 KOL/建设者账号，讨论 TapeOut 与 AI 工具，非项目官号。）, @YikunChen1983（个人 KOL（昆哥），以 TapeOut 教程与 AI 工具分享为主，非项目官号。）, @baltexio（跨链隐私兑换产品已上线运营，属成熟产品，并非极早期打新。）, @Cedar_0x（个人 Builder 账号，做 TapeOut 积木小工具与参赛，非项目官号。）, @btc1668899（个人生态速览/行情 KOL，非项目官方账号。）, @repponet（已发币上线且产品已 live，属成熟项目非极早期打新）, @perptools（已上线运行的 perp DEX，属成熟产品非极早期）, @Satflow（已上线运营的 Ordinals 交易/借贷平台，属成熟项目）, @itsovercall（已发币 $OVER 且应用已上线运营，属成熟项目）, @xmaquina（RCM 协议已 live 且为代币化投资平台，属成熟/基础设施类）, @Kinetiq_xyz（Elysium 已 live 上线，属成熟项目非极早期）
- 404/失效 (2): @lilykumaS2, @GIWA_by_
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3060)：ufNext=1315, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['打新']
