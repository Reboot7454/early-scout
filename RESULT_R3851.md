# RESULT R3851

- 时间：2027-01-02 14:01 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 147（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 103.7 -> 103.677 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 1, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 344 -> 394 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=37 nonNft=29 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=47)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=374, bytes=2989224)

## 新收录 (0 张)

- 无新增收录

## 观察 / 拒绝

- watch (2): @luciaprotocol（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 官号确认Pre-TGE空投与封闭测试开放，TGE计划Q1 2027，仍可参与。）, @caissonone（命中基础设施/Marketplace 规则兜底转 watch | DS原判: X Layer 上基于 Uniswap v4 的代币发射基础设施，官号极早期且已上线可参与，符合打新收录。）
- reject (32): @CreateMeAGame（这是已上线运作的 AI 游戏生成产品（已有 86 个游戏），没有代币、铸造或白名单机制，因此不是加密打新机会。）, @ATLASDegens（Ink 链上的 5,555 个 NFT 已于 10-26 sold out，铸造窗口已过且无新预告。）, @KazzYuzaNFT（这是个人 KOL 交易员账号，分享别人的项目 alpha，不是项目自己的官号。）, @RebelAnts（这是 2022 年的老 NFT 项目，Sherwood Rebels 已在 6 秒内 mint 完，处于铸造结束后的阶段。）, @XEvrenAksel（这是个人科技和生活博主，内容是对 AI 和欧洲的吐槽，没有项目或打新信息。）, @KanghailinA（这是用 AI 做生意的个人日记账号，记录电商上架日常，与加密打新无关。）, @0xOuyk（这是个人抽象或接单类型的账号，没有项目官方信息与打新机会。）, @louisregis（这是 ProprXYZ 创始人的个人账号，项目已经成熟运营（收入 $7.8M，并有 Polymarket 合作），不是早期可参与的机会。）, @eliotpeper（这是科幻作家的个人号，内容是关于写作与阅读的，与加密打新无关。）, @LeshaPav（这是个人 KOL 账号，只参与并转发别人的 WL 抽奖，不是项目官号。）, @leftclickbuynft（艺术家个人品牌号长期运营，非极早期可参与打新项目。）, @Treggs6（个人KOL账号，无项目官号发行或可参与预告。）, @sonsofsatoshi0（已发行的BTC Ordinals老项目，无仍在进行的早期参与窗口。）, @ZKProofport（隐私ZK基础设施项目，非打新发行且无代币参与预告。）, @DogiDrc20（2023年已发行的DRC20老项目，非极早期打新。）, @nadoHQ（成熟交易所产品，已有百亿交易量，非极早期项目。）, @tydrohq（Kraken支持的成熟借贷协议，已上线且非极早期打新。）, @blockscout（2019年运营至今的开源区块浏览器，属基础设施老项目。）, @Quotrons404（ERC-404 NFT已上线交易，推文为成交播报，非早期可参与。）, @SuperSwapINK（已上线运营的 Ink 上代币化市场交易平台，非极早期新项目，且推文多为新闻搬运。）, @NFTX_（2020年成立的老牌 NFT 流动性协议，已成熟运营，非极早期项目。）, @Brokers_on_Ink（Ink 上 NFT 账户型交易台，已上线 Perps beta 并持续运营，非极早期新发射。）, @Arkada_gg（Web3 社区任务/声誉基础设施平台，已成熟运营，非极早期打新项目。）, @crypmatrx（个人号，自称创始人推广 A Network，非项目官方号，且内容为个人宣传。）, @gardenfi（2023年成立的比特币跨链桥项目，已成熟运营，非极早期打新标的。）, @inkyswap（Ink 上已运营的 meme 发射台 InkyPump，非极早期新项目。）, @ink_dca（Ink 上已上线 V2 的 DCA 工具，非极早期新项目，且为工具类基础设施。）, @lunar_finance（2025年成立的跨链兑换桥项目，已成熟运营，非极早期打新标的。）, @sweep_haus（官号 2023 年创建、上千推文，NFT 发射台/市场已长期上线并跑积分活动，非极早期新项目，官号也无 mint/预售预告。）, @EMPEROR158519（个人/KOL 号（bio 写明 Crypto Analysts），内容为替 TapeOut 生态做宣传与视频，非项目官方推特本身。）, @Archie_XRPL（XRPL 新闻/八卦媒体号，只是转述第三方（艺术家商店 coming soon、DMCA 纠纷），官号自己并无发行预告。）, @scout_sensei（通用产品投票展示板（SEO/AI 曝光），与加密打新无关，且官号 0 推文、无任何预告。）
- 404/失效 (1): @https
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3852)：ufNext=394, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['台子/Meme']
