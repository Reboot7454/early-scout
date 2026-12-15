# RESULT R2987

- 时间：2026-12-15 08:25 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 150（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 2、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 64）
- GetXAPI: balance_total 21.491 -> 21.286 | spendUsdEst≈0.1480
- smartFollow: {"calls": 18, "newHits": 7, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 782 -> 832 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=64 nonNft=58 | keywordSentToDs=22 | nonKwSentToDs=10 (probed=60)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=2 | dsFallback=false
- docsSynced: true (candidates=373, bytes=2818579)

## 新收录 (6 张)

- morphliquidity｜Morph｜@morphliquidity｜打新｜focus:false｜links.x=https://x.com/morphliquidity｜极早期Solana DLMM流动性项目，官号已发CA并公布路线图Phase1/2上线，仍处早期可参与。
- openparameters｜open parameters｜@openparameters｜打新｜focus:false｜links.x=https://x.com/openparameters｜极早期Solana项目，官号发布模型上链视频与证明，$op交易费支付，仍处早期。
- ellipticlabssol｜Elliptic labs｜@ellipticlabssol｜打新｜focus:false｜links.x=https://x.com/ellipticlabssol｜极早期Solana密码学工具项目，官号发布多个视频演示与产品，仍可参与。
- cableagents｜Cable｜@CableAgents｜打新｜focus:false｜links.x=https://x.com/CableAgents｜极早期官号仅2推、低关注，已发CA与文章，AI自主发币定位明确，按极早期收录。
- dendranetwork｜Dendra Network｜@DendraNetwork｜挖矿｜focus:false｜links.x=https://x.com/DendraNetwork｜官号推家用GPU挖AI推理得DNDR、miner kit 可直接下载、主网coming soon，极早期仍可参与。
- zecnero-org｜Zecnero｜@zecnero_org｜挖矿｜focus:false｜links.x=https://x.com/zecnero_org｜官号自有，主网12-13刚启动，CPU可挖、无预挖、无预售，仍可自建节点与矿工参与，仍属极早期可参与。

## 观察 / 拒绝

- watch (4): @_pearlcomputer（官号有Coming soon预告但项目已上线运营且非极早期，暂列观察。）, @TollyLabs（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 官号推出 Bitcoin RGB 发射台 Tollypad，现处 signet 测试网极早期且仍可参与，属发射台收录。）, @Poqum_wallet（极早期后量子BTC钱包、开源可试用，但属钱包基础设施且无代币/激励，先列观察。）, @Stillslats（Base 上极早期代币化股票借贷应用已上线并有小额真实使用，但暂无代币或发行计划，列观察。）
- reject (22): @Jun__Yoo（个人研究员账号，非项目官号，不收。）, @francescpicc（个人账号，非项目官号，不收。）, @realfi_co（已上线稳定币项目，非极早期，不收。）, @Oliver6768（个人CEO账号，非项目官号，不收。）, @thematt_ross（个人账号，非项目官号，不收。）, @itl_brazil（老项目 InterLink 的地区社区号，手机挖矿已成熟带8M用户，无新发行、非极早期。）, @bitflow（Stacks 第一大 DEX，2022年即成立并长期运行，产品已上线，非极早期。）, @crypto_ninjas（加密新闻媒体号，仅做 CAS20、量子安全等快讯报道，非项目官方号。）, @mosfik_eth（个人 KOL/开发者号，发 TapeOut 生态自建工具与项目点评，非项目官方号。）, @QasedNetwork（$QSD 已于 12-12 上线并建池、mint 窗口已过，仅剩公共测试网预告，不再是可参与的打新。）, @GraniteBTC（2023年成立的 BTC 抵押借贷协议，产品与积分计划已运行多年，非极早期。）, @pantheonvaults（已上线90个Creator Index Vaults并有多枚代币与APR数据，非未开盘极早期项目。）, @VelarBTC（老项目且已有代币，2月发生PerpDEX资金被提取事件，最新推文停留在3月，无新打新机会。）, @one_bns（2023年起的Stacks域名身份老项目，已有成熟产品与代币，属基础设施类，非极早期。）, @NoosProtocol（NOOS已发币并有主网排放、DEX流动性与燃烧数据，属已上线运行项目，非未开盘早期。）, @useautonomo（$AUTONOMO已发币并有合约与开发者日志第46天，产品运行中，属已上线项目。）, @schiffygld（已在Robinhood Chain发币且属游戏类（Pupkins），规则明确游戏与已发币不收录。）, @ArkadikoFinance（2021年起的Stacks稳定币老项目，USDA已长期运行，非极早期。）, @PQabelian（$ABEL早在2022年发行，主网与仪表盘已运行、已有大量屏蔽账户数据，属老项目。）, @jackiewupimc（个人中文账号，发内容为个人感悟与Tape相关言论，非项目官号且无任何发行/参与预告。）, @xing8047（个人号，内容为游戏推广与转推，非项目官号，无打新预告。）, @stx（老项目STXTools/Tenero已上线并更名，非极早期，无新打新预告。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R2988)：ufNext=832, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['GO盘']
