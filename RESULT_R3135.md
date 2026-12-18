# RESULT R3135

- 时间：2026-12-18 10:59 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 147（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 60）
- GetXAPI: balance_total 134.873 -> 134.716 | spendUsdEst≈0.1450
- smartFollow: {"calls": 18, "newHits": 1, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1948 -> 1998 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=35 nonNft=35 | keywordSentToDs=20 | nonKwSentToDs=10 (probed=55)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 | dsFallback=false
- docsSynced: true (candidates=431, bytes=2928280)

## 新收录 (1 张)

- flatbits-qbit｜Flatbits｜@flatbits_qbit｜打新｜focus:false｜links.x=https://x.com/flatbits_qbit｜Qbit 链首个 P2MR 铭文系列，10K 全链上像素 PFP、协议与工具全开源，极早期可参与

## 观察 / 拒绝

- watch (5): @nftsupply（官号 0 推、仅 10 粉无任何自我说明，无法确认项目定位，暂列观察）, @pins_qbit（Qbit 上 P2MR 开放铭文协议与开源工具，偏基础设施标准而非具体发行资产，暂列观察）, @variance_xyz（定位为 Gambling 2.0 区块链且被 alpha 频道捕获，但官号 0 推未开口，先列观察）, @boboboro_roboto（新号 4 推且无 bio、无官网、时间线无内容，仅被 alpha 频道捕获，待官号实际发声再定）, @xlayer（零推文、零简介、仅58关注，且账号2014年即创建，无法确认是该项目的官方推特与可参与状态，先列观察，下轮重判。）
- reject (24): @SuperteamSG（Solana 生态社区/黑客松活动号，非打新项目、非极早期，不属雷达范围）, @RiolaAdri58499（个人生活号，仅 3 推、内容为红包与日常，无项目、无官网、无 mint 线索）, @kboysen（个人号（公关从业者），内容为职场与生活随笔，无任何加密项目要素）, @griffinjack（个人/VC 账号，讨论 AI 与消费观点，非项目官方推特、无打新要素）, @VieiraWarg（纯转推的个人交易者号，0 条原创、无项目信息、非官方推特）, @crypto_ninjas（加密新闻媒体号，只报道安全/CAS20 资讯，非项目官号，也没有可参与的打新动作）, @RamsesExchange（2022 年已上线的多链 DEX，Epoch 56 已运行至 Robinhood、HyperEVM、Elysium 等链，属老项目，并非极早期项目）, @perptools（DEXTools 官方永续 DEX，已上线并在 LayerZero Atlas 运行，已进入 Season 2 积分，属成熟项目，非极早期）, @Tokenized99（个人 KOL 号，内容为 Pi 与手机挖矿 App 邀请码推广，非项目官方推特）, @ApyPulsePro（DeFi 收益率数据与科普内容号，没有代币发行，也没有可参与的打新或 mint 动作）, @DogiDrc20（2023 年 Dogecoin 首个 DRC-20 老项目，持币过万、DAO 与 veDOGI 治理已运行，并非极早期）, @DEFADE_（Solana 打新扫描、信号工具，DEFADE Signals 已上线约两周，属已上线分析产品，非极早期可参与的打新标的）, @Kevin_ZX0（个人创作者账号，发布 TapeOut/BEM 艺术与日常内容，非项目官方推特）, @conduitxyz（企业级区块链基础设施服务商，成立多年，服务 Plume、Polygon、Ronin 等客户，属基础设施，非打新标的）, @envio_indexer（成熟区块链索引/API 基础设施，已商业化多年并推出 Envio Cloud，属基础设施，非极早期）, @Icebergdotcash（冰层已上线运行并有$ICE代币流通、多次回购与分红数据，属已发币的老项目，非极早期打新。）, @inscribenow_io（2023年即运营的Ordinals老发射台，已有多次售罄与免费认领活动，非极早期，且本轮无新官号预告。）, @mempoolsurfer（个人开发者账号，发布自建工具hyperdrive及boop.it动态，并非项目官方推特。）, @IamTapout（个人KOL号，仅搬运TapeOut/$BEM内容与喊单，非项目官方推特。）, @spongemochi（个人开发者账号，发布tapetape-bot SDK等技术内容，不构成项目官号。）, @rakibmahmud2025（Web3内容创作者/撸毛KOL个人号，代发多条项目推广，非项目官方推特。）, @CryptoLoser9（个人投资人/KOL账号，评论TapeTok、TapeSwarm等生态现象，非项目官方推特。）, @xing8047（个人账号，内容为娱乐圈闲聊与游戏拉新返佣，非项目官方推特。）, @EMPEROR158519（个人社区成员账号，转述TapeAI/$BEM实验，非项目官方推特且无参与窗口。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3136)：ufNext=1998, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['挖矿']
