# RESULT R2857

- 时间：2026-12-12 15:01 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 151（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 3 + 候选复核 60）
- GetXAPI: balance_total 5.2 -> 5.038 | spendUsdEst≈0.1490
- smartFollow: {"calls": 18, "newHits": 1, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 516 -> 566 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=41 nonNft=36 | keywordSentToDs=20 | nonKwSentToDs=10 (probed=61)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 | dsFallback=false
- docsSynced: true (candidates=433, bytes=3046193)

## 新收录 (0 张)

- 无新增收录

## 观察 / 拒绝

- watch (0): 无
- reject (30): @yaowenjiaozi_（个人CM/KOL号，非项目官方推特，内容为晒收益与游戏日常，无自有打新事件。）, @Hector001X（个人NFT玩家号，仅申请他项目白名单，非项目官方推特。）, @morenatiyahh（模特/创意人个人生活号，与加密打新无关。）, @openface_ai（开源AI模型归档基础设施，官号明确声明无公司无代币无产品，不属打新。）, @CalypsoMeme（项目已发币上线pump.fun并登陆DEXScreener，不属仍可参与的未开盘早期项目。）, @IMDK312（交易员/KOL个人号，推文为晒meme收益与行情观点，非项目官方推特。）, @ittaia（分布式计算研究者个人号，发布密码学博客，非项目官方推特。）, @Graham_008（个人AI/加密KOL号，推他项目$PAYAI，非项目官方推特。）, @Mcatxmr（项目号$MCAT已launched on Stonkfun发币上线，不属仍可参与的未开盘早期项目。）, @Qepe_OnSol（官号已公布CA并上线交易，属已发币上线，不属未开盘仍可参与项目。）, @BreathOfEstova（Monad 上的像素 MMORPG，公开 Alpha 已上线并持续更新补丁，属游戏且已开盘，不在收录范围。）, @crypto_ninjas（加密新闻与研究媒体号，只做 CAS20 等标准新闻解读，非项目官号亦非发射台。）, @playcambria（浏览器 MMO，$RSGP 代币与 OpenSea 交易已于十月上线，属已发币老项目。）, @Dogepay_DRC20（Dogecoin 上的 DRC-20 老项目，市场与钱包功能已上线运营两年，非极早期。）, @rwaperp（RWA 永续合约交易平台已上线并进入 reduce-only 阶段，属成熟 DeFi 产品，非极早期打新。）, @NoosProtocol（AI Agent 结算层，NOOS 代币已主网流通并持续调整排放，属已发币项目。）, @ZeroKnownHQ（Robinhood Chain 上的代币安全检测基础设施，采取自建 API 与订阅模式，属基础设施类不收。）, @flarememecoins（Flare 生态链上数据与 meme 币检查类分析号，属媒体/工具，不发项目。）, @newonpolsia（Polsia 平台的新用户应用播报机器人号，发帖五十万条，非项目发行官号。）, @BalganoxKingdom（自称非官方更新号，BLX/LRGK 已上线交易且已发生跑路，仅 11 关注无任何新发行计划。）, @cellframenet（2018 年上线、CELL 早已发币的成熟公链，仅发节点版本更新，非极早期可参与项目。）, @tidecoin（2020 年创世、TDC 早已流通的 PoW 老币，仅发钱包更新，非极早期可参与。）, @bittensor（TAO 早已成名的成熟网络，该号零原创仅转推，无任何极早期参与信息。）, @OndoPerps（Ondo 旗下已上线的股票永续产品，交易入口已开放，属成熟产品而非极早期打新。）, @Firelightfi（已上线且有约 5000 万美元承保规模的 DeFi 保险协议，非极早期项目。）, @ConnorSullie（Firelight CSO 的个人账号，内容为项目宣传与招聘，按规则排除个人号。）, @cexius_exchange（已运营的中心化交易所，只做 Vote-to-List 投票，不是极早期可参与发射台或新资产首发。）, @FortySaidIt（博彩推广型 KOL 个人号（Rainbet 赞助），无项目官号属性，按规则排除。）, @BroSick69（个人 KOL/建设者号，转述 TapeOut 生态动态，非项目官方账号。）, @musty_xbt（NFT/链上玩家个人号兼社群 CM，内容为个人晒图，非项目官方。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R2858)：ufNext=566, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['GO盘']
