# RESULT R3033

- 时间：2026-12-16 07:29 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 154（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 2、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 10.864 -> 10.696 | spendUsdEst≈0.1520
- smartFollow: {"calls": 18, "newHits": 1, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 3082 -> 15 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=43 nonNft=39 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=60)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=401, bytes=2849396)

## 新收录 (0 张)

- 无新增收录

## 观察 / 拒绝

- watch (1): @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: DogeOS 上可编程代币发射台官方号，2026-11 新建、仅 16 推 30 粉，官号已发预告视频并称即将上线，处于测试网阶段仍可参与。）
- reject (33): @tax_cuts（生物医药 AI 创业者个人号，与加密打新或代币发行无关）, @yizzle_ev（预测市场自营交易员个人号，正在招人，并非项目官号）, @sigdonator（预测市场交易员个人号，仅发布播客和聚会动态）, @1stprompt（AI 开发者个人号，讨论开源模型越狱与量化，没有加密预告）, @thisisan_dy（个人号，仅分享第三方 Notties 白名单链接，不是项目官号）, @getmintmoney（伦敦支付公司官网号，发布支付清算与对账营销内容，没有代币或 mint）, @smolemaru（已发币老项目艺术家，仅随口提到想在 Ink 上做新东西，没有具体预告）, @lauradang0（个人号，正在 Corgi 招聘市场岗位，与加密打新无关）, @ibmcrypt_sol（仅有转推的 KOL 或剪辑号，没有一条原创内容，没有项目官方迹象）, @_b33ts（Coinbase 设计师个人号，发布生活向梗图，与打新无关）, @TAVEXAMINI（Google Play 上已正式运营的挖矿休闲游戏，TVX 已分发一个月、近 800 账户参与，属已上线游戏类，非极早期打新。）, @realfi_co（RealFi 真实世界收益稳定币已上线多链（sUSDrf 市值约 320 万美元），属成熟 DeFi 产品而非极早期打新。）, @vesuxyz（Vesu 是 Starknet 上已成熟运行的借贷协议（曾发生预言机事故并完成恢复），属老项目非打新。）, @crypto_ninjas（加密新闻与研究媒体号，只做行情/事件解读，非项目官方号，按规则媒体号不收。）, @EkuboProtocol（Ekubo 是 Starknet 上已上线并占主导地位的 AMM 基础设施，属成熟老项目，非极早期打新。）, @rialto_xyz（Rialto 已在 Robinhood Chain 上线并披露月交易量数据，属运营中的股票代币交易平台，非极早期打新。）, @flarememecoins（Flare 生态数据分析/资讯频道，只跟踪 FXRP 金库流向与借贷数据，无自有发行，非打新。）, @trovesfi（Troves 是 Starknet 上已上线多时的收益金库协议，且 10 月遭攻击损失约 8.6 BTC，属老项目风险事件期，非打新。）, @ereborbank（Erebor 是美国持牌商业银行，做存贷与信贷业务，无加密代币发行与打新参与方式。）, @QuantumCats（已上线老项目，NFT 已铸造并在 Wizard Portal 交易，非极早期打新。）, @Bitcoin_Punks_（2023 年已铸造的 Bitcoin 10k PFP 老项目，无新 mint。）, @bitcoinshroom（2024 年 Ordinals 老合集，无新 mint 或预告。）, @Dog_Planet_ERC（多链老 NFT/游戏项目，代币已在 Base 流通，非极早期打新。）, @baltexio（已上线隐私跨链兑换产品，非极早期发行。）, @nomorelabs（老 On-chain Art 合集，新系列已推迟至明年，无当前可参与 mint。）, @perptools（已上线永续 DEX，非极早期发行。）, @MaHaDi71Dm（个人 KOL/免费 mint 聚合号，非项目官号。）, @Kinetiq_xyz（Elysium 已上线（非 testnet/Announced），且为老项目。）, @BuildXrp（个人开发者号，非项目官号，且 BloxBroker 为社区 NFT mint 非极早期项目官号。）, @upshift_fi（稳定币收益与账户基础设施，已上线30+链并与Uphold等落地合作，属成熟DeFi协议而非极早期打新。）, @AnchorWatch（比特币冷存储托管保险与 Trident Vault 服务，成熟B2B业务，无代币发行或极早期参与入口。）, @Re7Labs（DeFi 收益策展方，vault 已在 Morpho、Derive、Plume 等上线运行，属成熟协议，非极早期。）, @bittensor（TAO 已上线多年的老项目，官号原创为0、全部转推，无任何极早期 mint 或参与入口。）
- 404/失效 (1): @fablesf
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3034)：ufNext=15, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['Elysium']
