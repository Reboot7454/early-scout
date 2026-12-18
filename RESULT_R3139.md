# RESULT R3139

- 时间：2026-12-18 12:58 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 134（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 52）
- GetXAPI: balance_total 134.11 -> 133.968 | spendUsdEst≈0.1320
- smartFollow: {"calls": 18, "newHits": 1, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2148 -> 2198 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=28 nonNft=28 | keywordSentToDs=16 | nonKwSentToDs=10 (probed=46)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=6 | dsFallback=false
- docsSynced: true (candidates=426, bytes=2923307)

## 新收录 (1 张)

- variance-xyz｜Variance｜@variance_xyz｜GO盘｜focus:false｜links.x=https://x.com/variance_xyz｜官网 variance.xyz 明确定位“Gambling 2.0 区块链”，2026-11 新建极早期且未见发币，满足“项目官号 + 极早期仍可参与”两条即收。

## 观察 / 拒绝

- watch (5): @nftsupply（极早期（10粉、0推文、无官网），仅名称与 NFT 供给相关，官号未发过任何预告，先列观察待其发声。）, @boboboro_roboto（2026-12-14 新建、0 推文、无官网无简介，仅梗式名称，官号未发任何预告，列观察。）, @orisondev（官网 orison.dev 与 @OrisonLabs 已上线且极早，但 0 推文、简介仅“By @OrisonLabs”，未见预告或可参与方式，先列观察。）, @Agnostify（官号已发视频招募 waitlist、仍极早期可参与，但账号定位为面向企业的 AI 代理服务，无任何代币或加密线索，暂列观察。）, @xlayer（它仅被第三方（@coinop_tape）关联提及；该账号 2014 年注册，零推文，无官网、无简介、仅 58 关注，没有任何官方预告或可参与信息，先列观察。）
- reject (20): @RiolaAdri58499（中文个人生活号（自述“希望新号不要被封了”），无官网、无项目定位、无预告，非项目官方号。）, @ivanidze404（个人生活与 UGC 号（转租公寓、点评 bot、旅行吐槽），无加密项目定位与任何预告。）, @jsmarr（Anthropic Claude Code 团队成员个人技术号，内容为职业动态与个人观点，非项目官号。）, @SuperteamSG（Solana 新加坡创始人社区活动号（黑客松、生态活动播报），属社区主办方而非发币项目，且非极早期。）, @ginnyxlo（拼图品牌 Odd Pieces 创始人个人号，内容为消费品业务复盘，与加密/打新无关。）, @arney（blockchain.com 商务负责人个人号，以转推与推广老牌公司业务为主，无新项目或极早期预告。）, @RamsesExchange（多链 DEX 已运行至 Epoch 56，RAM/xRAM 与投票体系早已上线，属成熟项目而非极早期。）, @perptools（官方称已全量上线并进入 Season 2 交易积分期，属已上线永续 DEX 台子。）, @xploralx（XPLX 已在 Raydium LaunchLab 发币并清完 150 SOL 联合曲线、App 已上架双端，属已上线项目。）, @crypto_ninjas（加密新闻媒体号，内容为安全损失、BTC 转账等资讯，无任何项目发行或参与机会。）, @ApyPulsePro（DeFi 收益数据追踪与分析账号，推文为 APY/TVL 解读，非项目方也无可参与的发行。）, @DogiDrc20（DOGI 为 2023 年发行的 DRC-20 社区代币，已有万级持币与 DAO，属老项目已发币。）, @DEFADE_（代币风险扫描/信号工具（DEFADE Signals 已上线两周），属工具类产品，无自身发行计划。）, @conduitxyz（成熟区块链基础设施服务商（RaaS），客户含 Polygon、Plume、Ronin，属基础设施且非早期。）, @envio_indexer（区块数据索引与 API 开发工具，产品成熟（HyperIndex/HyperSync/HyperRPC），属基础设施。）, @Icebergdotcash（产品早已上线运营，$ICE 已发币流通，并公布回购与赔付数据；这不是极早期项目，也不存在新的 mint 或预售机会，因此不收录。）, @HanLiDV（这是个人 KOL 打卡式持仓账号，长期持有并宣传 $BEM、TapeOut，不是项目官方账号，也没有新的发行或参与窗口。）, @mempoolsurfer（这是个人开发者账号，发布开源编译器 hyperdrive（把 Solidity 编译到 Starknet）；它不是项目官方账号，也没有代币、预售或可参与的机会。）, @xing8047（这是个人 KOL 账号，不发布项目官方信息；推文推广 tapegame 游戏拉新、返佣和聊天群，属于游戏与个人号，不收录。）, @EMPEROR158519（这是 TapeOut 社区的个人成员账号，转述 BEM/TapeAI 的实验并称「soon 发视频」，但它不是项目官方账号，没有官方 mint 或可参与入口。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3140)：ufNext=2198, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['打新']
