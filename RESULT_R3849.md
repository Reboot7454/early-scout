# RESULT R3849

- 时间：2027-01-02 13:01 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 156（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 64）
- GetXAPI: balance_total 103.81 -> 103.795 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 1, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 244 -> 294 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=48 nonNft=40 | keywordSentToDs=22 | nonKwSentToDs=10 (probed=58)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=2 | dsFallback=false
- docsSynced: true (candidates=376, bytes=2991820)

## 新收录 (0 张)

- 无新增收录

## 观察 / 拒绝

- watch (5): @DiabloGrok5sol（项目自己的官号（含独立站和 pump.fun CA），但 01-02 已发币上线并可交易，不属于「未开盘、仍可参与」的极早期，暂列观察。）, @Twinspalace（第三方 alpha 分享号，不是项目官号；它提到 @whalesonink（Jan 4 mint）和 @Wizart_INK（Jan 3 免费 mint），需要另查这两个项目的官号。）, @Brokers_on_Ink（Ink 上经纪人 NFT 和 Perps beta 已上线，仅预告 Commission Desk「very soon」，暂无开放 mint 入口。）, @ink_dca（Ink 上 DCA 工具 V2 已上线，元旦仅模糊预告「Something is getting built」，无 mint 细节，暂列观察。）, @sweep_haus（多链NFT发射台兼市场，运营已久（2023起、2.5万粉），属成熟平台而非极早期新项目，仅有常态积分/Sweep Streaks活动、无新mint预告，故列观察。）
- reject (27): @oslopraiz（NFT 圈个人 KOL 号；日常吐槽和转发，不涉及新项目首发，不是项目官号。）, @ATLASDegens（Ink 上 5,555 的 NFT 已于 10-26 售罄并完成 reveal，项目已上线且 mint 关闭，不再可参与。）, @KazzYuzaNFT（个人交易/alpha 博主（@Lurk_Labs 创始人），提供二手打新信息，不是项目官号。）, @RebelAnts（Robinhood Chain 上 3,333 个 Sherwood Rebel 已免费 mint 并在 6 秒内售罄，项目进入游戏与二级阶段，不满足「仍可参与」的极早期。）, @XEvrenAksel（中文个人博主，内容为 AI 模型评测和欧洲生活观察，与加密打新无关。）, @KanghailinA（个人创业日记号（用 AI 开网店），与 crypto 打新完全无关。）, @0xOuyk（个人账号（@SOCIETY_KK 的 Builder），内容为日常闲聊和台子套利，不是项目官号。）, @RemyBlaireNews（NYSE 财经主播个人或媒体号，只发布宏观新闻与行情评论，不是项目官号。）, @Treggs6（个人KOL号，讨论Launch to Seed与代币设计，非项目官号且无新发射）, @sonsofsatoshi0（Bitcoin Ordinals老项目，已上线且无新mint预告）, @ZKProofport（ZK隐私基础设施，非打新/发射台，属基础设施不收）, @DogiDrc20（DRC20老项目已上线，仅提新市场即将到来，非新发射）, @colony_fund（$COLONY已上线16天，属已发币老项目，非极早期）, @luciaprotocol（已发$LCI并开启空投与TGE Q1 2027，属已发币项目）, @nadoHQ（Kraken团队成熟交易所，已上线运营，非极早期）, @SuperSwapINK（已上线代币化市场平台，推文多为新闻搬运，非极早期）, @caissonone（已上线4天、88个代币已发射并有$ONE回购销毁，属已发币项目）, @Veda_Labs（成熟链上金库基础设施，与MetaMask/Kraken合作，非打新）, @tydrohq（Ink 上由 Aave 支持的借贷协议已上线，接入 Kraken Pro，规模超过 $1B，属成熟 DeFi，非极早期。）, @blockscout（2019 年起开源多链浏览器，服务 3000 多条链，属基础设施，无发行事件。）, @Quotrons404（Ink 上 ERC-404 合集已发行，官号目前只播报二级成交，mint 已结束，非仍可参与。）, @NFTX_（2020 年起的老牌 NFT 流动性协议，只做 2027 招商和 404 支持，非极早期。）, @Arkada_gg（多链任务/声誉平台长期运营，有奖励活动但无代币首发或早期 mint，属成熟基础设施。）, @inkyswap（Ink 上一键发币台 InkyPump 已运营数月，近期只有积分和游戏运营，无新发行机会。）, @lunar_finance（EVM、SVM、Stellar 跨链兑换桥已运营约两年，只有新年愿景和 TG 上线，无发行事件。）, @gardenfi（2023 年起的成熟比特币跨链桥，100+ 钱包和应用接入，无早期 mint 或代币发行。）, @LayerZero_Labs（LayerZero 为已发币上线老项目（ZRO），该号仅2条推文谈自购ZRO，属基础设施且非打新，明确排除。）
- 404/失效 (1): @ethena_labs
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3850)：ufNext=294, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['打新']
