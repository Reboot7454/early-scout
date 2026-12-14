# RESULT R2957

- 时间：2026-12-14 17:01 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 150（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 58）
- GetXAPI: balance_total 28.309 -> 28.142 | spendUsdEst≈0.1480
- smartFollow: {"calls": 18, "newHits": 1, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2399 -> 2449 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=65 nonNft=60 | keywordSentToDs=19 | nonKwSentToDs=10 (probed=60)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=9 | dsFallback=false
- docsSynced: true (candidates=385, bytes=2848796)

## 新收录 (2 张)

- heronmarkets｜Heron｜@HeronMarkets｜Elysium 生态｜focus:false｜links.x=https://x.com/HeronMarkets｜官号 2026-12-02 新建（48 粉、19 条推）极早期，已在 Elysium 部署上线 HIP-3/HIP-4 互换市场并开放数据源，尚无代币，仍可参与。
- pitoncoreteam｜Piton Network｜@PitonCoreTeam｜挖矿｜focus:false｜links.x=https://x.com/PitonCoreTeam｜Telegram 手机挖矿钱包，首期测试网挖矿进行中、仍可加入，官号明确表示后续阶段待公布，属于极早期且可参与的项目

## 观察 / 拒绝

- watch (3): @trytalp（极早期AI项目但无代币/发行预告，仅产品benchmark）, @artemis_intel（极早期链上分析工具，官号预告新功能但无代币发行）, @nipuxx（极早期AI推理项目，官号预告release soon但无代币/链上参与）
- reject (24): @UpscaleTrade（已上线运营的Web3自营交易平台，非极早期打新项目）, @teton_ai（医疗AI硬件公司，非加密项目）, @0xKreko（个人KOL/画师号，非项目官号）, @Peenutslmao（个人交易员号，非项目官号）, @NeetikaBansal（Stripe高管个人号，非加密打新项目）, @alexmichael（个人号，非项目官号）, @OtherGamesXYZ（Otherside生态游戏活动号，游戏类不收）, @perptools（DEXTools 旗下永续 DEX，产品早已上线并有大量真实交易量，属已上线老项目而非极早期打新。）, @OrdiLinkTrade（产品与 $ORDILINK 已主网上线并做回购销毁/无手续费活动，属已发币上线项目，无可参与的早期打新窗口。）, @exoticdotxyz（预 IPO 股票敞口交易平台已正式上线运营（DeepSeek pre-IPO 市场 live），非极早期可参与打新。）, @RunicAI_（已在推文公布 CA、代币已发射上线，且为 Etchy 数据问答工具，属已发币工具类而非打新。）, @lakzonevn（Mint 日历/Alpha 聚合 KOL 号，非项目自身官号，不构成可收录的发射主体。）, @blupryntco（合规区块链基础设施老项目（2024 年成立、华盛顿），属基础设施类，无早期打新入口。）, @Polyester（2024 年成立的成熟 DEX 项目，产品在 Testnet 持续迭代已非极早期，且无代币/白名单参与窗口。）, @newonpolsia（平台自动播报用户新应用的聚合信息流（50 万条推文），非项目自身官号打新号。）, @NoosProtocol（NOOS 代币已主网上线并持续产出/销毁（日排放 30 万枚），属已发币老项目。）, @emcd_io（老牌比特币矿池官方号，仅发布挖矿行情和科普内容，没有极早期、可参与的发行机会）, @folio_market（Folio 是代币化股票交易产品，也是 Uniswap v4 hook 类基础设施；waitlist 已关闭，没有代币发行或铸造，因此不符合打新范围）, @hydration_net（Hydration 是已上线主网的老 DeFi 协议，正在处理漏洞事件后的修复，没有极早期打新机会）, @WecanGroupSwiss（Wecan 是合规 AI 平台，$WECAN 早已上线并可在 SwissBorg 交易，属于老项目，没有早期发行）, @KuCoinFutures（KuCoin Futures 是交易所合约业务的官方号，只发布行情与活动推广，不涉及新资产发行）, @WeAreTellor（Tellor 是老牌去中心化预言机项目（2019 年至今），只发布主网升级和协议科普，没有早期发行机会）, @blockfrost_io（Blockfrost 是 Cardano API 服务商，已公告关停并迁移至 Demeter，没有打新机会）, @mezzanine_fi（Mezzanine 是成熟的 DeFi 收益分层协议，代币早已上线，没有早期发行或铸造活动）
- 404/失效 (1): @SelfProtocol
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R2958)：ufNext=2449, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['GO盘']
