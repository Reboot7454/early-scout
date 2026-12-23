# RESULT R3405

- 时间：2026-12-24 02:28 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 155（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 18、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 64）
- GetXAPI: balance_total 115.721 -> 115.718 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 1, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2980 -> 3030 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=75 nonNft=73 | keywordSentToDs=22 | nonKwSentToDs=10 (probed=58)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=2 | dsFallback=false
- docsSynced: true (candidates=392, bytes=2933361)

## 新收录 (0 张)

- 无新增收录

## 观察 / 拒绝

- watch (3): @jyatrofsky（艺术家个人号，KiSSletoe 已开放且为既有 NFT 项目，非极早期新发射。）, @moonwalker408（社区/个人号，Extracted0nes 预告为11月旧帖且无官号新确认，当前仅日常互动。）, @InferaPad（Solana AI 推理平台官号，但已发 $INFERA 且推文为产品工具介绍，无 mint/预售预告。）
- reject (29): @Offscriptman（AI创意设计个人号，无项目/代币/打新线索，非加密项目官号。）, @Wraithnodes（Robinhood 链上 NFT 项目，公开 mint 已 live 并售罄中，非仍可参与的极早期打新。）, @JotaJotaFly（内容创作者/社区经理个人号，仅转发他人项目，非项目官号。）, @BiaLos（NFT 收藏者/个人号，BlowFlyHQ 为既有社区项目，非极早期新发射。）, @snappai_（体育赛事 AI 预测工具，非加密打新项目，无代币/发射线索。）, @uncensoredlab（AI 聊天/研究工具，非加密项目，无代币或打新线索。）, @autobrik（机器人研究个人号，非加密打新项目，无代币/发射线索。）, @DAMM_Capital（成熟DeFi量化机构，ARGt/Morpho等产品已上线运营，非极早期打新，无新mint或预售）, @Auto_Router（AI模型路由SaaS工具，非加密发行项目，无代币、无mint，属基础设施不收）, @Testnetly（测试网指南聚合媒体号，非项目官号，自身不发行代币，属资讯工具不收）, @ZKGraph（协议已在Solana/Starknet上线且自身代币已发币流通，不属极早期新收录范围）, @dailydotxyz（成熟艺术平台（5.5万推文），今日mint为第三方艺术家作品，非极早期项目官号）, @nadoHQ（Kraken团队背景的成熟永续交易所，已上线运营并办交易竞赛，非极早期）, @tydroHQ（Aave驱动的成熟借贷市场（TVL达10亿美元）并已上Kraken Pro，非极早期）, @DenariaFinance（Arbitrum永续合约平台已上线并办交易活动，perps项目硬排除，非极早期）, @Peplord（PulseChain个人KOL/资讯号（PulseTickers），非项目官方发行，不收）, @heypcbai（AI PCB设计SaaS，非加密打新项目，无代币或mint，基础设施类不收）, @CrusherHODL（PulseChain 生态 KOL/分析师，非项目官号，无新发射或可参与机会。）, @stitchdegen（Meme 研究 KOL，内容为代币分析与行情，非项目官号。）, @OndoPerps（Ondo 旗下已上线永续合约产品，非极早期新项目。）, @dr_pegger（PulseChain 宏观分析 KOL，非项目官号。）, @InkNameService（Ink 链域名服务已上线一周，非极早期新发射。）, @ProprXYZ（Prop firm 产品已运营，非极早期新项目。）, @VexicanHexican（PulseChain/HEX 社区 KOL，非项目官号。）, @DeFiTriggs（PulseChain 社区 KOL，非项目官号。）, @yourfriendSOMMI（行情/宏观 KOL，非项目官号。）, @starkfiapp（Starknet DeFi 工具已发布多版本，非极早期新发射。）, @SOCKETProtocol（2021 年成立的老牌跨链路由基础设施，已上线成熟产品并完成代币发行，推文全为生态集成与 API 宣传，无任何极早期窗口或可参与 mint。）, @mayan（2022 年成立的跨链桥/求解器路由协议，已有成熟产品与大量合作，属基础设施老项目，无早期参与或 mint 机会。）
- 404/失效 (2): @https, @particxle
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3406)：ufNext=3030, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['挖矿']
