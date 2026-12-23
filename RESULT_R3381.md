# RESULT R3381

- 时间：2026-12-23 14:00 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 142（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 116.153 -> 116.151 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 2, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1780 -> 1830 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=35 nonNft=34 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=44)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=363, bytes=2887084)

## 新收录 (2 张)

- newl1-meme｜NewL1｜@NewL1_Meme｜台子/Meme｜focus:false｜links.x=https://x.com/NewL1_Meme｜BNB Chain新链Meme发射台极早期官号，明确pre-launch且仍可参与，符合发射台收录。
- novaralaunch｜NOVARA｜@novaralaunch｜台子/Meme｜focus:false｜links.x=https://x.com/novaralaunch｜由项目自己运营的 Solana 发射台（launchpad），官号12-23新建、仅4条推，平台仍在开发，但交互预览与 $NOVARA 均开放参与，符合「有官号且极早期仍可参与」两条门槛，归入台子/Meme。

## 观察 / 拒绝

- watch (2): @Blockpaws88（像素 paws 主题号，无官网无预告内容，仅定位模糊，暂列观察。）, @StarkQuanta（命中基础设施/Marketplace 规则兜底转 watch | DS原判: Starknet 上无许可 NFT 发射台，官号已宣布 Genesis 3333 供应 mint 进行中，极早期可参与）
- reject (30): @memehubtrade（已发币并进入NFT销售与Creator Fee分发阶段，属已上线项目而非极早期。）, @ShareholderRH（政治/慈善主题社区页，非加密打新项目，无代币发行或mint。）, @PayneLarkin3（英国政治个人号，与加密打新无关。）, @KrakenWalletHQ（Kraken官方钱包产品号，成熟基础设施，非极早期打新。）, @Zerodartz（隐私币研究者个人号，无项目发行或打新线索。）, @boot_GENESIS（AI模拟岛屿游戏/叙事项目，属游戏类，按规则不收。）, @fram_nansen（AI数据中心/算力基础设施项目，属基础设施类，按规则不收。）, @neuralcontlabs（工业物理AI基础设施公司，无官号推文与打新线索。）, @AbundanceRobots（机器人/劳动力转型公司，非加密打新项目。）, @Auto_Router（AI 路由基础设施产品，非打新/发射台，且已上线运营。）, @Uni_Hexa（已上线的 BTC 原生资产流动性市场，非极早期打新。）, @ZKGraph（已发币上线（有 CA）且已 live，非极早期可参与项目。）, @heypcbai（AI PCB 硬件设计工具，非打新/发射台，属基础设施。）, @Testnetly（测试网任务聚合媒体/工具号，非项目官号打新。）, @Peplord（PulseChain 生态 KOL/行情号，非项目官号。）, @Rates_Exchange_（利率互换 DeFi 产品已公开上线，非极早期打新。）, @CrusherHODL（PulseChain 生态 KOL/分析师个人号，非项目官号。）, @OndoPerps（Ondo 旗下永续合约产品已上线运营，非极早期打新。）, @dr_pegger（PulseChain 宏观分析 KOL，非项目官号，无打新动作）, @ProprXYZ（已上线运营的 perp/预测市场 prop firm，非极早期打新）, @VexicanHexican（PulseChain/HEX 社区 KOL，非项目官号）, @DeFiTriggs（PulseChain 社区个人号，非项目官号）, @yourfriendSOMMI（行情/宏观 KOL，非项目官号）, @conduitxyz（成熟区块链基础设施公司，非极早期打新）, @perptools（已上线运营的 perp DEX，非极早期）, @get_revuto（老项目 R token 挖矿，非极早期打新）, @cantaffordfood_（已发币上线 $FOOD meme，非极早期）, @EShoreSpaceflt（个人航天摄影爱好者账号，只发布发射场照片与3D模型，没有代币发行或打新计划，属于个人号而非项目官号。）, @Rayhan5511bd（Web3 内容创作者，并带有推广链接，多次发布 Bitget、AlphaX 推荐码和 TapeOut 推广帖，属于 KOL 推广号而非项目官号。）, @justbrunoc（个人博主，主要聊行情、AI 和工具，发帖量17万，没有项目方身份，也没有任何发行或参与入口。）
- 404/失效 (1): @lev_sats
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3382)：ufNext=1830, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['台子/Meme']
