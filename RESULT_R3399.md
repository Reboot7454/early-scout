# RESULT R3399

- 时间：2026-12-23 23:13 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 150（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 115.838 -> 115.837 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 3, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2680 -> 2730 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=66 nonNft=64 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=51)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=380, bytes=2915520)

## 新收录 (2 张)

- slotepq｜SLOTE｜@SlotePQ｜台子/Meme｜focus:false｜links.x=https://x.com/SlotePQ｜12-23 新建的 Solana 极早期官方推特，粉丝仅 16，官号连续发帖介绍抗量子金库和公平发射并开 AMA；按新收录要求，官方推特且仍在极早期可参与。
- bitseedsetchy｜BitSeeds｜@BitSeedsEtchy｜打新｜focus:false｜links.x=https://x.com/BitSeedsEtchy｜官方推特粉丝仅 55且刚发币，12-23 宣布 $XSEED 在 Etchy 首发、DEX 即将上线，仍处于极早期，CA 已公布且可参与，因此收录。

## 观察 / 拒绝

- watch (2): @thesis_markets（极早期官号有官网与定位，但 0 推文、无任何参与或开盘信息，暂列观察）, @Primamarkets（极早期官号定位 Solana 信息市场，但 0 推文、无官网与参与信息，暂列观察）
- reject (30): @AntiHerdtrader（交易应用已上线并已发币，属已上线老项目，非极早期打新。）, @InferaPad（已发币 $INFERA 并上线产品，属已上线项目，非极早期。）, @MisturWolf（个人 KOL 号，非项目官号，不收。）, @WhaleFinance（新闻行情聚合媒体号，非打新项目。）, @rybinfx（个人系统艺术家账号，非加密打新项目。）, @KazzYuzaNFT（个人交易 KOL 号，非项目官号。）, @Bheem_Lounge（交易信号/社区服务号，非打新项目。）, @SupremeJacket33（个人交易感悟号，非项目官号。）, @bizzxbt（个人 KOL 号，无项目发行信息。）, @strollerno（育儿理念倡导账号，非加密项目。）, @RexSolis_Rei（个人号，仅推广自家代币与安全科普，无独立项目官号定位）, @Auto_Router（AI 模型路由基础设施产品，非打新/发射台，且已上线运营）, @boidsemerge（AI 群体智能研究/模拟项目，非加密打新，无代币或发射预告）, @Testnetly（测试网任务聚合媒体/工具号，非项目官号，无自身代币或发射预告）, @ZKGraph（已发币上线（$ZKGRAPH 锁仓、桥、永续规划），属已上线老项目）, @coinage_media（Web3 媒体号，非项目官号，无打新动作）, @Alpaca_Swap（已发币上线（ALPACA 质押已 LIVE），属已上线老项目）, @Peplord（PulseChain 生态 KOL/行情号，非项目官号，无打新动作）, @CrusherHODL（PulseChain 生态 KOL/分析师个人号，非项目官号）, @heypcbai（AI PCB 硬件设计工具，非加密打新项目，无代币或发射预告）, @dr_pegger（PulseChain 宏观评论 KOL，仅有观点无项目发行，非极早期打新标的）, @guac_gg（2023 年已上线并已发币的 Solana 老项目，新 launchpad 属内部产品更新）, @OndoPerps（Ondo 官方永续交易产品已上线成熟运营，无早期发行或打新机会）, @VexicanHexican（HEX/PulseChain 社区情绪号，无项目发行或参与信息）, @ProprXYZ（已成熟运营的自营交易平台（有收入），预测市场仅 waitlist，非极早期项目）, @UseEachXyz（空壳账号，无 bio、无官网、0 推文，无法判断项目）, @DeFiTriggs（PulseChain 社区号以转推和喊单为主，无项目或打新信息）, @yourfriendSOMMI（42k 粉行情评论 KOL，无项目发行或参与信息）, @starkfiapp（Starknet 上的 DeFi CLI/AI Agent 工具，4 月起已多次发版并自述无第三方审计，属于基础设施项目，且无代币首发或预售事件。）, @SOCKETProtocol（2021 年成立的跨链路由大项目，最新推文停在 11 月，属于成熟基础设施，无新发行或可参与机会。）
- 404/失效 (3): @solc, @TryMandates, @DarwinLabsX
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3400)：ufNext=2730, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['打新']
