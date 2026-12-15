# RESULT R3001

- 时间：2026-12-15 15:26 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 150（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 56）
- GetXAPI: balance_total 17.829 -> 17.625 | spendUsdEst≈0.1480
- smartFollow: {"calls": 18, "newHits": 2, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1482 -> 1532 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=53 nonNft=50 | keywordSentToDs=18 | nonKwSentToDs=10 (probed=61)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=8 | dsFallback=false
- docsSynced: true (candidates=379, bytes=2817861)

## 新收录 (4 张)

- bnblarvas｜BNB Larvas｜@BNBLarvas｜打新｜focus:false｜links.x=https://x.com/BNBLarvas｜官号自述10k Larvas即将登陆BNB Chain并开放RT+留钱包参与，互关仅2的极早期NFT项目，符合官号自发预告收录条件。
- clankerterminal｜clanker terminal｜@clankerterminal｜台子/Meme｜focus:false｜links.x=https://x.com/clankerterminal｜1天前创建、零转推全原创的新官号，自述已记录倒计时并暗示soon将统一时间启动，符合极早期官号自发预告即收录。
- twenight-28｜TWENIGHT｜@twenight_28｜打新｜focus:false｜links.x=https://x.com/twenight_28｜2026-12-14创建的极早期Solana流动性质押项目官号，官网已上线并在简介挂出代币CA，仍可参与，符合极早期收录。
- wartimeerc20｜War Time｜@WartimeErc20｜台子/Meme｜focus:false｜links.x=https://x.com/WartimeErc20｜2026-12-14创建的极早期以太坊meme项目官号，已自述新增$8,000 V4池流动性并上线pfp生成器，仍可参与。

## 观察 / 拒绝

- watch (2): @TollyLabs（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 官号发布RGB launchpad与signet测试网v1.3，仍可参与，属极早期比特币原生发射台。）, @GIWA_by_Upbit（命中基础设施/Marketplace 规则兜底转 watch | DS原判: Upbit 官方推的 OP Stack 链，官号极新（36 推/2 万粉）且主网尚未上线、测试网仍在运行，属极早期且可参与（测试网/节点/开发）。）
- reject (22): @realfi_co（USDrf/sUSDrf 稳定币已上线以太坊与 Cardano、市值约$3.2M并有10.5% APY，属已运行的成熟DeFi产品，非极早期打新。）, @BitshiftEnt（像素/体素游戏开发工作室，属游戏方向且账号2024年至今已长期运营，非极早期打新或发射台。）, @iiamjeph（个人AI内容KOL账号（5万推文），发布AI工具与视频作品，非项目官方账号。）, @jpomie（PayPal支付业务高管个人账号，讨论agentic commerce，非项目官号。）, @robertjfclarke（Satflow/Qbit创始人个人账号，推文为Ledger Taproot安全提醒与生活内容，非项目官号且项目已运营。）, @divikkk1（个人开发者账号，其$LAST（pump.fun）代币已发行并vir​al投票，属个人号+已发币，不符合极早期官号收录。）, @bitflow（2022年成立的老项目，Stacks上成熟DEX，已发币上线，非极早期。）, @NEMO_AI_HUB（已发币并持续挖矿分发，属老项目/挖矿盘，非极早期新发行。）, @pantheonvaults（已上线90个Creator Index Vaults并有多链产品，属成熟项目非极早期。）, @dogeunicom（$CARDI已在Dogecoin主网挖矿上线，属已发币项目。）, @GraniteBTC（2023年成立，已上线借贷产品与积分计划，属成熟项目。）, @Se_gunMM（个人KOL号，转发挖矿/空投推广，非项目官方号。）, @VelarBTC（2023年老项目，已发币且PerpDEX遭攻击，非极早期。）, @one_bns（2023年成立，BNS域名产品已上线运行，属成熟项目。）, @ArkadikoFinance（2021年成立的老DeFi协议，USDA稳定币已上线，非极早期。）, @PinkBrains_io（DeFi 研究与新闻聚合媒体号（DefiIgnas/Web3Arthur 共创），非项目官方，无任何可参与的极早期发行或 mint。）, @perptools（perp DEX 已上线运营并刚接入 LayerZero ATLAS 开盘，属成熟运营阶段，非极早期可参与新盘。）, @btc1668899（个人 KOL 的 TapeOut 资讯与中文解读号（非项目官号），只转述社区项目动态，自身无发行。）, @MaHaDi71Dm（第三方 NFT 免费 mint/任务聚合推广号，内容全是别家项目外加返佣链接，非项目官方。）, @stx（已上线老产品，品牌已迁至 @tenero_io 并于 6 月后停更，本号仅留迁移公告，非极早期新项目。）, @WallStConqueror（个人美股/BTC 行情观点号，以情绪输出与个股点评为主，非项目官方、与 Tape/电路无关。）, @xing8047（个人 TapeOut 社区 KOL，推文以游戏拉新返佣链接与生活内容为主，非项目官方发行号。）
- 404/失效 (2): @1, @Segunmm
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3002)：ufNext=1532, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['台子/Meme']
