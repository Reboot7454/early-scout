# RESULT R3291

- 时间：2026-12-21 16:59 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 109（SmartFollow 17、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 1、五核心栏 KW 1、Mentions 0 + 候选复核 56）
- GetXAPI: balance_total 121.828 -> 121.717 | spendUsdEst≈0.1070
- smartFollow: {"calls": 17, "newHits": 1, "errors": 1}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 397 -> 447 (kept=50)
- laneReads: {"LayerZero": false, "Tape/电路": false, "GIWA": true, "DogeEVM": false, "BTC": false, "Starknet": false, "kwCore_打新": false, "kwCore_挖矿": false, "kwCore_台子/Meme": false, "kwCore_CAS20": false, "kwCore_GO盘": false, "kwCore_Elysium": true}
- keywordPromoted=42 nonNft=42 | keywordSentToDs=18 | nonKwSentToDs=10 (probed=59)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=8 | dsFallback=false
- docsSynced: true (candidates=369, bytes=2894660)

## 新收录 (2 张)

- useglug｜GLUG｜@UseGlug｜台子/Meme｜focus:false｜links.x=https://x.com/UseGlug｜今日新建官号（3推/27粉）的 Ink 发射台，已上线仍可参与，官号自称现在 live。
- stratsfinance｜Strats Finance｜@StratsFinance｜打新｜focus:false｜links.x=https://x.com/StratsFinance｜官号宣布新策略产品线预存款「open soon」，TGE 预期 2027Q1，仍可参与且属新代币首发。

## 观察 / 拒绝

- watch (1): @otomate_trade（Ink 上发射台官号预告「Ink Season / next week」，但账号已一年、上千推，非极早期，先观察。）
- reject (25): @stencil_labs（开发工具/终端产品，已并入 fal，非打新项目）, @IamVeeraa_（个人 KOL 号，内容为 AI 工具推广与转推，非项目官号）, @Therminkdotxyz（$THERMINK 已上线 Ink 并已开盘交易，非极早期可参与）, @santamousesol（$SANTAMOUSE 已发币上线，内容为 meme 视频，非极早期可参与）, @SeizeEndowments（个人账号（斯坦福教授），非项目官号）, @afterpartyworld（游戏项目，按规则游戏类不收）, @rootbitlang（开源编程语言/开发工具，非打新项目，官号明确无代币）, @hydra_ai_base（$HYDRA 已发币上线并已烧毁份额，非极早期可参与）, @Robodata_（$DATA 已发币上线，产品已运行，非极早期可参与）, @tectonicxyz（后量子加密基础设施/媒体科普号，非打新项目）, @PeapodsFinance_（Peapods 是已发币并运营多年的波动率挖矿与指数产品，官号推文停在 02-03，且新叙事已迁到独立官号 @StratsFinance，并非极早期新盘。）, @aoTheComputer（AO/Arweave 生态大型基础设施，主网与代币早已运行；推文中只有 PermawebOS 版本更新，非打新或 mint 预告。）, @CurrentSUI（Sui 上 Current 借贷/USDC Vault 已上线、经多家审计并开放存款，属成熟 DeFi 产品，不是极早期。）, @obligatecom（Obligate 是 2020 年成立的合规数字证券平台，oTFY v2 只是既有产品的迁移预告，不满足极早期门槛。）, @AftermathFi（Sui 上 Aftermath 的永续与股票、商品市场已上线并持续上新标的，推文是产品更新与后量子密钥，并非新发行项目。）, @Ducatstable（Ducat 主网已于 12-16 上线且已空投 DUCAT，属已发币上线项目，不满足极早期仍可打新的门槛。）, @SentinelP2P（Sentinel 是 2017 年起的去中心化 VPN 基础设施，现仅进行 Solana 迁移治理提案，与打新无关。）, @usedotai（Base 上 Dot 已发币并运营 AI 产品、质押与订阅收入，数据公开，属已上线成熟产品而非极早期打新。）, @GravityChain（Galxe 旗下 Gravity L1 主网与代币 G 早已上线，推文是测试网升级与后量子路线，不属极早期。）, @RealityFi_xyz（Reality 是 Bitget 系 RWA 发行平台，AUM 超 2 亿美元、8 个 rToken 已上线，属成熟业务而非极早期打新。）, @ArcadiaFi（2021年上线、2.5K推特且产品已全量运行的流动性管理协议，属老项目非极早期。）, @Kinetic_Markets（Flare 上三年存量借贷协议，仅新增 FLR 隔离市场，非极早期打新。）, @owneydotapp（已运行的 Agent 化 DeFi 收益产品，只有业绩周报，无新代币或预参与窗口。）, @AxiymFinance（机构级稳定币清算基础设施，无代币首发或公众可参与的早期窗口，属基础设施不收。）, @ratelbot（$RATEL 已在 Elysium 上线且产品已公开发布，属已发币上线，非早期打新。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3292)：ufNext=447, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['台子/Meme']
