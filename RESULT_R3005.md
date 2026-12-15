# RESULT R3005

- 时间：2026-12-15 17:27 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 149（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 4、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 16.806 -> 16.598 | spendUsdEst≈0.1470
- smartFollow: {"calls": 18, "newHits": 10, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1682 -> 1732 (kept=50)
- laneReads: {"LayerZero": false, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": false, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=64 nonNft=62 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=62)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=382, bytes=2818212)

## 新收录 (3 张)

- imperialperps｜Imperial｜@ImperialPerps｜打新｜focus:false｜links.x=https://x.com/ImperialPerps｜极早期 perps 终端官号，闭测凭 Discord 邀请码仍可参与，points 计划已上线，属可参与打新候选。
- agentic404｜Agentic Network 404｜@agentic404｜打新｜focus:false｜links.x=https://x.com/agentic404｜官号极早期（仅 1 推、带视频），BNB Chain 上 DN404+AI+后量子叙事，白名单已开放可申请。
- dogeunicom｜DogeUni｜@dogeunicom｜挖矿｜focus:false｜links.x=https://x.com/dogeunicom｜DAV-PoW 挖矿刚于 12/14 在狗狗币主网激活，活跃矿工仅 5 个，极早期仍可参与。

## 观察 / 拒绝

- watch (9): @abitzamines（个人号以 BloxBroker 创始人身份发 NFT mint 预告（mint 在几天后、社区配额已发），应跟踪项目官号 @Bloxbroker 而非本号。）, @Cresco0m（极早期 Solana 代币化股票/儿童理财项目官号，Family 学习版已开放公测但无代币或预售动作，先观察其代币化股票路线是否落地。）, @hyperloopfi（官号 0 推文、bio 与官网皆空，无任何官方发布或第三方有效线索，无法建卡，暂列观察待官号发声后复评。）, @TollyLabs（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 官号处于极早期且在推 RGB 原生发射台 Tollypad，signet 测试网已开放领测试币体验，仍可参与。）, @wickbacktrade（新账号（2026-11-30 建号、官网已上）但官号 0 推文，未亲自公布任何可参与信息，先列观察。）, @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: DogeOS 官方背书的极早期发射台官号，关注数仅 27、推文 13 条，测试网已可参与且即将上线。）, @outrun_market（官号仅有 6 条转推、无任何原创预告，无法确认官方是否自行公告，暂列观察。）, @oonacompany（关注 37、零推文、简介仅「human company」，无任何项目定位或官网，暂列观察。）, @BARRIERest2026（账号 12/9 刚建、零推文、无官网，简介仅「barrier-ing things」，证据不足，暂列观察。）
- reject (22): @havelaw11（个人韩语交易/空投 KOL，内容为 Jumper 空投数据与宏观资讯，非项目官号。）, @Kathydotxyz（个人 VC/观点号，谈 AI agent 交易与规模化，无项目发布或可参与动作。）, @adam__xyz（个人创始人号（@withghost），内容是内容营销/VC 评论，与加密打新无关。）, @explabsai（YC S26 开源 AI 网关/LLM API 基础设施，无代币与打新动作，不属雷达范围。）, @0xpips_（零原创推文、仅转推的个人号（FX/NFT），无任何项目信号。）, @pngtyler（个人 YouTube 营销教练号，主业卖 skool 课程，与加密打新无关。）, @hammerminer（矿机硬件厂商，官网售卖 BTC/DOGE/LTC 静音矿机并推固件更新，无代币发行或可参与打新入口，非极早期项目。）, @bitflow（Stacks 上成熟 DEX，2022 年建号、官网 App 已运营 3 万+ 关注，非极早期新盘。）, @vesuxyz（Starknet 借贷协议 Vesu 已上线运营多年，近期内容为 oracle 事件善后，非极早期项目。）, @DiscoveryAlert（澳洲矿股/资源股新闻订阅服务（Geologists 团队盈利性订阅），非加密打新或代币挖矿项目。）, @crypto_ninjas（加密新闻媒体号（5.7 万关注、7.6 万推），纯新闻解读，非项目官号或极早期标的。）, @pantheonvaults（Pantheon 已上线 90 个 Creator Index Vault 并运行代币分配与 APR 机制，属已发币运营项目，非极早期新盘。）, @EkuboProtocol（Starknet 上头部 AMM，2023 年建号、协议已成熟运营（隐私交换与 Shadow Accounts 已上线），非极早期。）, @NEMO_AI_HUB（NEMO 代币已发币并持续挖矿、发奖励与质押，属已上线运行项目，非极早期可参与打新。）, @GraniteBTC（Trust Machines 旗下成熟 BTC 借贷协议，积分计划已运行数月，非极早期打新。）, @trovesfi（Starknet 成熟收益聚合协议，10 月已遭攻击并暂停金库，非极早期打新。）, @_wayland（私募股权/RWA 平台，仅限美国合格投资者，非加密代币打新方向。）, @886Studios（创业加速器（10 万美元换 8% SAFE），非代币发行或加密发射台，不在收录方向。）, @VelarBTC（2023年上线且已发$VELAR的老项目，PerpDEX池刚遭利用，非极早期新币打新。）, @one_bns（2023年已运行的Stacks BTC域名老项目，已有代币与产品，非极早期。）, @ArkadikoFinance（2021年创立、已在Stacks运行的稳定币协议老项目，非极早期。）, @GIWA_by_Upbit（Upbit旗下L2链属基础设施，仅测试网运行、无主网与代币，非打新标的。）
- 404/失效 (1): @1
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3006)：ufNext=1732, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['挖矿']
