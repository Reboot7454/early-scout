# RESULT R3029

- 时间：2026-12-16 05:29 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 158（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 2、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 66）
- GetXAPI: balance_total 11.629 -> 11.448 | spendUsdEst≈0.1560
- smartFollow: {"calls": 18, "newHits": 1, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2882 -> 2932 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=58 nonNft=53 | keywordSentToDs=23 | nonKwSentToDs=10 (probed=64)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=3 | dsFallback=false
- docsSynced: true (candidates=399, bytes=2846177)

## 新收录 (1 张)

- useodallmarkets｜Odall Markets｜@useodallmarkets｜打新｜focus:false｜links.x=https://x.com/useodallmarkets｜12-07 新建官号仅 5 推，AI 推理算力竞价市场刚上线并同步在 pumpfun 发币，极早期仍可参与

## 观察 / 拒绝

- watch (1): @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: DogeOS 背书的极早期可编程发射台官号，已发预告视频、仍可参与，符合极早期官号收录）
- reject (31): @lazersays（个人号，发美食/城市生活内容，仅提及就职机构，无打新预告）, @lauradang0（个人号，Corgi 市场招聘与日常内容，非打新官号）, @ibmcrypt_sol（KOL/剪辑号，原创仅游戏推广，非项目官方号）, @_b33ts（个人号，Coinbase 设计师日常闲聊，无项目预告）, @CyberRektruck（韩语行情/分析 KOL，发第三方盘面解读，非项目官号）, @CryptoNataNata（Kraken 员工个人号，内容为 AI 创作与日常，无打新预告）, @0xTangle（个人 KOL/BD 号，多数推文为 Hyperliquid 闲聊，非项目官号）, @dumbnamenumbers（0xFacet 联合创始人个人号，讨论 EIP-8182/rollup 基础设施，非新发项目）, @0xZerah（付费群 meme KOL，只发二段喊单与持仓记录，非项目官号）, @realfi_co（RWA 稳定币项目已在以太坊上线并运行质押生息，非极早期、无新打新入口）, @vesuxyz（Starknet 老牌借贷协议，已长期运行并曾发生预言机清算事故，非极早期）, @crypto_ninjas（加密新闻与链上研究媒体号，非项目官方打新号）, @EkuboProtocol（Starknet 头部 DEX 已稳定运行多年，产品全量上线，非极早期）, @hollows_nft（NFT 多阶段铸造已结束（部分已超额锁定），官号自 9 月后无新 mint 预告，不再可参与）, @flarememecoins（Flare 链上数据追踪/播报号，非项目方或其发行标的，无参与入口）, @trovesfi（Starknet 收益策略协议已运行，10 月遭攻击后多金库暂停，非极早期机会）, @OranguNation（2022 年老 NFT/艺术内容项目，仅有日常创作视频与实体分发，无新 mint 窗口）, @ereborbank（美国全国特许实体银行，无代币或链上打新参与渠道）, @SaimunSiam03（这是个人KOL布道号，主要转发TapeOut生态内容，并不是项目官方推特，按规则不予收录。）, @keepitKrocco（这是成熟meme角色IP号，只发日常表情包和图文，官号没有mint或预售预告，也没有可参与入口。）, @QuantumCats（这是2023年的比特币BIP-420 NFT，早已全部发行、现在可在市场购买，不属于极早期，也不是仍可参与的发行阶段。）, @hamieverse（这是已经上线的TCG/IP项目，近期在办锦标赛和发lootbox，没有新mint或预售预告，已进入成熟运营期。）, @Bitcoin_Punks_（这是2023年的比特币铭文NFT老项目，早已完成铭刻，当前只有二级市场交易与画廊更新，不属于极早期。）, @bitcoinshroom（这是Ordinals铭文老项目，铭文早已发行，推文只是回顾既有作品并附铭文链接，没有新发行或可参与窗口。）, @TomatooKingdom（这是多链NFT收藏品项目，各系列已在Unisat、Ordbit、OpenSea等市场上架售卖，没有新的mint或预售预告，不属于极早期。）, @baltexio（这是隐私跨链swap产品，已上线并推出Personal账户与返现，推文都是功能科普和合作更新，没有打新或预售入口，不是极早期项目。）, @Kinetiq_xyz（这是成熟机构项目，Elysium已于11-09宣布上线，并已召开Q4投资人电话会，当前不是极早期可参与的发行窗口。）, @perptools（这是DEXTools官方perp DEX，产品已在LayerZero ATLAS上线，有现货、积分和预测模块，属于成熟台子，不是极早期打新。）, @MaHaDi71Dm（该账号是第三方 NFT 与免费 mint 汇总账号，不是项目官方账号，且建号于2024年、非极早期，不符合两条收录门槛）, @upshift_fi（建号于2024年的稳定币收益金库基础设施，已在30+链上线，非极早期打新项目且无新发行、铸造可参与）, @AnchorWatch（该账号是2022年起运营的比特币托管保险与 Trident Vault 企业服务，无代币发行或打新机会，不符合极早期可参与的标准）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3030)：ufNext=2932, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['打新']
