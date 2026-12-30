# RESULT R3722

- 时间：2026-12-30 21:16 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 143（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 109.108 -> 109.106 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 3, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 128 -> 178 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=68 nonNft=66 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=43)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=450, bytes=3067174)

## 新收录 (1 张)

- squidfiends｜Squid Fiends｜@SquidFiends｜台子/Meme｜focus:false｜links.x=https://x.com/SquidFiends｜极早期 DN404 项目官号，2,220 NFT 官号自发布预告、有独立官网，training 可参与

## 观察 / 拒绝

- watch (3): @Qubit_protocol（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 官号建于2026-12-26、仅13推/7粉，后量子L1测试网、网页钱包与每24h水桶已上线，可立即参与且极早期。）, @auralaunchorg（命中基础设施/Marketplace 规则兜底转 watch | DS原判: LitVM上的募资/发射台官号，公开beta进行中并在12-28预告「主网closer than you think」，仍可参与且主网未上线。）, @OpportunityDeFi（链上期权协议已上线并推积分与大使计划，可参与但非新开盘/铸造，暂列观察。）
- reject (30): @bando100x（个人交易/喊单号，无项目官号定位，非打新项目）, @Onepeterrr（个人号，转推为主，无自有项目官号预告）, @EnjoyOmakase（个人交易号（fomo 平台），非项目官号）, @Jeetius（个人交易 call 号，带推广链接，非项目官号）, @INKpawnFi（已发币 $PAWN 并上线的 Ink 流动 NFT 借贷基础设施，非极早期打新）, @bloodclientapp（Solana RPC 客户端基础设施，非可参与的早期打新资产）, @MrCampbell（个人号（Ink 基金会 CMO），非新项目官方账号）, @bugmithresearch（安全研究/漏洞赏金机构，非打新项目）, @Gabyyweb3（AI 研究 KOL 个人号，新闻科普为主，非项目官号）, @Treggs6（个人KOL号，内容为代币观点与Launch to Seed评论，非项目官号。）, @alloco_fi（已正式上线BNB Chain并开放mint，属已发币上线项目，非极早期。）, @caissonone（X Layer发射台已运行，65个代币已发射并有交易量，属已上线老项目。）, @HumanBehindArt（官号零推文，无任何预告或可参与信息。）, @OnChainGm（已上线多链产品与faucet聚合平台，属已运营老项目。）, @miningunivers3（挖矿项目资讯/评测KOL号，非项目官号。）, @luciaprotocol（已发币LCI并开放空投与封闭beta，TGE定于Q1 2027，属已上线项目。）, @ocelot_fi（杠杆代币产品已上线多市场，属已运营项目，非极早期。）, @amiasmg（QED投资人个人号，内容为金融科技观点，非项目官号。）, @MiningWithVijay（挖矿推广与新闻搬运KOL号，非项目官号。）, @deloraprotocol（跨链稳定币/资产转移API属基础设施，产品已上线并与Aqua0、Seametry、Tempo等多家集成，非极早期打新机会。）, @QEDInvestors（老牌Fintech风险投资机构官号，发布行业报告与观点，非加密打新项目。）, @Bakxys（LayerZero Labs CBO的个人号，内容为公司观点与转发，非项目官号。）, @LayerZero_Labs（LayerZero Labs的持仓/声明号，ZRO早已上线，属老项目且无新参与窗口。）, @axxel_ai（AI量化交易终端已正式上线并推返佣拉新，非极早期新项目。）, @blakecduncan（Alchemy工程师个人号，发技术评论与ETH生态观点，非项目官号。）, @LoopScale（Solana订单簿借贷协议已成熟运营，多金库上线，属老项目非极早期。）, @HalseyHuth（个人号（PayBox 创始人/投资人视角），非项目官号，无任何打新或预售预告。）, @PayBox（AI agent 钱包产品已上线多端（iOS/Android/桌面/Web），属成熟基础设施，非极早期可参与打新。）, @newgodev（个人安全研究员账号，发布开源工具，非项目官号，无打新线索。）, @0xOBSlDlAN（个人资讯/宏观快讯号，内容为行情与新闻综述，无自有项目或打新预告。）
- 404/失效 (1): @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3723)：ufNext=178, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['GO盘']
