# RESULT R3142

- 时间：2026-12-18 14:29 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 140（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 133.557 -> 133.406 | spendUsdEst≈0.1380
- smartFollow: {"calls": 18, "newHits": 4, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2298 -> 2348 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=52 nonNft=50 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=45)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=426, bytes=2923988)

## 新收录 (3 张)

- joinsinguiarity｜Join Singularity｜@joinsinguIarity｜台子/Meme｜focus:false｜links.x=https://x.com/joinsinguIarity｜极早期 AI agent 生态官方号，官网已上线并发布预告视频/图片，agents 可通过 circles 发行代币，仍可早期参与。
- qshieldcheck｜QShield｜@Qshieldcheck｜Elysium 生态｜focus:false｜links.x=https://x.com/Qshieldcheck｜极早期官号（1 粉丝、11 推文），官号宣布 $QSHIELD 在 Elysium 重启发行并发放持有者空投，仍可参与
- growflorin｜Florin｜@growflorin｜台子/Meme｜focus:false｜links.x=https://x.com/growflorin｜Elysium 上极早期发射台，官号已发预告并上线 FLORIN，仍可参与。

## 观察 / 拒绝

- watch (3): @nftsupply（仅被 Discord #alpha-1 捕获，官号 0 推文、无官网和项目说明，先列观察不建卡。）, @boboboro_roboto（仅 Discord #alpha-1 捕获，官号无推文、无官网、bio 为空，无法确认预告，先列观察。）, @orisondev（有官网 orison.dev，但官号 0 推文无预告，仅 Discord 捕获，先列观察等官号发声。）
- reject (28): @FOSSHumanityOS（开源软件项目但已发 pump 代币并已上线交易（自述市值超12万美元），按规则已发币上线不收。）, @monkeydexfun（已发币 $MDX 并在 Ape League 交易，且为飞镖对战游戏平台，非极早期未开盘打新。）, @MazeOfGains（Ink 生态迷宫游戏，已有玩家、代币燃烧与奖励机制，属游戏且非极早期新开盘。）, @SlaterHeil（个人账号（KAST 增长负责人），非项目官方号，不收录。）, @sentrylauncher（已运行约一年的 token launch/交易产品（220 推文、产品多次更新），非极早期仍可参与的新开盘。）, @arney（个人账号（Blockchain.com BD 负责人），非项目官方推特，不收录。）, @RamsesExchange（老牌多链 DEX，早于 2022 年上线并已发币，非极早期、无可参与的新发行）, @perptools（DEXTools 官方永续 DEX，已上线运营并已发币，非极早期）, @crypto_ninjas（加密新闻媒体号，属于资讯/科普类账号，非项目官号也无参与机会）, @caleb_banister（LayerZero 联合创始人个人账号，非项目官号，无新发行预告）, @arilitan（LayerZero 前 COO 个人账号，非项目官号且无新项目预告）, @DogiDrc20（Dogecoin 上 2023 年已上线的首个 DRC-20 老项目，已发币且非极早期）, @amiasmg（QED Investors 合伙人个人账号，非项目官号）, @QEDInvestors（风险投资机构官方账号，非可参与的代币/发射项目）, @Bakxys（LayerZero Labs CBO 个人账号，非项目官号，且 ATLAS 已上线）, @LayerZero_Labs（LayerZero 官方机构号，已发币 ZRO，非极早期打新项目。）, @blakecduncan（个人号，Alchemy 工程师，非项目官号。）, @LoopScale（已上线运营的借贷协议，老项目，非极早期。）, @HalseyHuth（个人号，MoonPay/PayBox 成员，非项目官号。）, @PayBox（已上线多平台的钱包/支付产品，非极早期打新。）, @flarememecoins（Flare 生态数据/科普媒体号，非项目官号。）, @ApyPulsePro（DeFi 收益数据/分析媒体号，非项目官号。）, @omniriskio（AI 风险情报分析媒体号，非项目官号。）, @SoftSyncAI（AI CRM SaaS 产品，非加密打新项目。）, @ryanzarick（LayerZero 联合创始人兼 CTO 的个人号，项目已发币并上线 ATLAS，不是极早期打新标的。）, @OrdDropz（已运营一年多的 Ordinals 发射台，账号几乎全部转发，未见自身新 mint 或预售官宣，不是极早期。）, @conduitxyz（Conduit 是 2022 年成立的企业级 Rollup 基础设施，属于成熟老项目，不收。）, @envio_indexer（Envio 是 2023 年起运营的链上索引与 API 基础设施，属于成熟工具类项目，不收。）
- 404/失效 (1): @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3143)：ufNext=2348, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['GO盘']
