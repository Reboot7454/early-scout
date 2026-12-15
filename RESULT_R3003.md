# RESULT R3003

- 时间：2026-12-15 16:27 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 150（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 3 + 候选复核 68）
- GetXAPI: balance_total 17.308 -> 17.118 | spendUsdEst≈0.1480
- smartFollow: {"calls": 18, "newHits": 2, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1582 -> 1632 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=67 nonNft=64 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=55)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=380, bytes=2817104)

## 新收录 (1 张)

- clickdotpad｜Clickpad ($CLICKPAD)｜@clickdotpad｜台子/Meme｜focus:false｜links.x=https://x.com/clickdotpad｜官号极早期(2026-11-30新建、2推)且两条均为带视频的项目预告，明写 Launchpad&交易App Coming soon、whitelist 即将对早期用户开放，仍可参与。

## 观察 / 拒绝

- watch (8): @TollyLabs（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 官号在 Bitcoin signet 上线 Tolly RGB 发射台 v1.3，公开测试阶段可用水龙头测试币参与，符合极早期、仍可参与的官方预告收录门槛。）, @wickbacktrade（官号极早期（2 粉、0 推文、2026-11-30 新建）且定位清晰，但官号自己未发布任何预告或参与入口，按规则先列观察。）, @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: DogeOS 官方背书的极早期发射台官号，仅 2 条推文、11 月新建，官号已发预告并上线测试网。）, @outrun_market（11 月新建极早期官号且有官网，但 0 条原创推文（6 条全转推），无法确认项目实质与是否发币。）, @oonacompany（9 月新建、仅 37 粉，但 0 推文且无官网，bio 只写 human company，无法判断是否打新，先观察。）, @dogeunicom（DAV-PoW $CARDI 挖矿 12-14 才上狗狗币主网（仅 5 台矿机）确实极早期可参与，但项目号 2024 年既有、代币已产出，先观察。）, @BARRIERest2026（12-09 新建、9 粉、0 推文、无官网，bio 仅 barrier-ing things，信息不足先列观察。）, @UWBcapital（12-13 新建、bio 写 Coming Soon 属官号预告，但 0 推文、无官网、无项目定位，信息不足先列观察。）
- reject (25): @divikkk1（个人开发者号，靠自制网站刷票爆红后已发 pump.fun 币 $LAST 并锁 dev 钱包，属个人号且代币已上线。）, @jack__sanford（2014年老号，Sherlock DeFi CEO 个人号，内容是安全审计行业评论，属老项目基础设施，无打新线索。）, @HamXspace（HAMX 代币已在 Pump.fun 上线（LIVE），且该号为卫星直播粉丝号，属已发币+非项目官号。）, @quoinmarkets（$QUOIN 已发币交易、金库已由手续费注资运行，Robinhood Chain 期权主产品已上线（仅手机版 soon），属已发币产品，非可参与打新。）, @pngtyler（YouTube 营销顾问个人号，推文均为 Skool 课程带货，与加密打新无关。）, @ImperialPerps（已运营的 perp 终端（6778粉、4502推、11个新市场已上线、Closed beta 与积分），属成熟 DeFi 产品/基础设施，无新币发行或预售线索。）, @Cresco0m（儿童理财教育 App（Cresco Family）open beta，明确不使用真钱、无代币/无 mint 或 whitelist 预告，属产品+教育非打新。）, @hyperloopfi（空号：0 条推文、0 粉丝、无简介无官网，无任何项目内容或预告。）, @NecYoyo（个人号（Tech guy/Talent scout），20 条全为转推、0 条原创，无项目官号内容与打新预告。）, @bitflow（2022 年创立、Stacks 上最大 DEX，产品成熟运营多年，非极早期项目。）, @vesuxyz（2024 年成立的 Starknet 借贷协议，已上线运营并有预言机事故善后记录，非极早期。）, @hammerminer（矿机硬件厂商，正在销售 BC08 等实体矿机并推送固件更新，非加密打新/可参与挖矿机会。）, @crypto_ninjas（加密新闻媒体号，CAS20 相关内容仅为标准新闻解读，按规则纯新闻媒体号不收。）, @pantheonvaults（已在 Solana 运营 90+ 个 Creator Index Vault 且代币已交易，属已上线运营项目，非极早期。）, @EkuboProtocol（2023 年创立、Starknet 上最大 DEX，产品已成熟运营，非极早期。）, @_wayland（合规私募股权平台（Rule 506(c) 仅限合格投资者），非加密打新且无公开 mint/发行可参与。）, @DiscoveryAlert（澳股矿业与能源资讯选股提醒服务，属股票行情类，非加密项目，按规则不收。）, @886Studios（面向创始人的创业加速器（$100K/8% SAFE），非代币或打新机会，不收。）, @GraniteBTC（2023 年成立的 BTC 借贷老项目，积分计划 11 月已上线，无新发行。）, @trovesfi（2024 年 Starknet 收益策略老项目，10 月遭攻击损失约 8.6 BTC 且金库暂停，无新机会。）, @NEMO_AI_HUB（2026-04 起持续运行、NEMO 代币已在挖矿流通，属已上线老项目，非极早期新机会。）, @VelarBTC（Velar 是 2023 年的比特币 DeFi/PerpDEX 老项目且已发币，还发生过流动性池被盗，不符合极早期仍可参与门槛。）, @one_bns（BNS One 是 2023 年已长期运营的 Stacks 比特币身份与域名项目，无新 mint、预售或早期参与窗口。）, @ArkadikoFinance（Arkadiko 是 2021 年起运营的 Stacks 老牌 USDA 稳定币协议，无新发射或早期参与机会。）, @PinkBrains_io（Pink Brains 是 DeFi 研究内容/媒体工作室，并非打通新项目的官号，无 mint 或早期参与入口。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3004)：ufNext=1632, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['Elysium']
