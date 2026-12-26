# RESULT R3538

- 时间：2026-12-26 23:45 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 146（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 113.645 -> 113.643 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 4, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 279 -> 329 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=49 nonNft=48 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=46)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=422, bytes=3003497)

## 新收录 (1 张)

- qeypad-pq｜Qeypad｜@Qeypad_PQ｜台子/Meme｜focus:false｜links.x=https://x.com/Qeypad_PQ｜BNB Chain首个ML-DSA-65后量子发射台，官号预告coming soon且极早期

## 观察 / 拒绝

- watch (2): @fliqgg（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 极早期 NFT launchpad 官号（tw=13、fwing=2），官号明确发布 whitelist open 申请预告，仍可参与）, @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: DogeOS生态模块化代币发射台，测试网已开放可参与，极早期官号）
- reject (31): @betty_okx（OKX 官方员工个人号，非独立项目官号，无打新标的）, @thequancat（已发币上线（$量子猫已上 OKX DEX 热搜），属已上线 meme 非极早期）, @zakk_okx（OKX 官方高管个人号，宣传自家钱包，非独立打新项目）, @ku2125133390752（个人 KOL 号，内容为行情评论与转述，非项目官号）, @0xRohitz（个人 KOL/营销号，内容为 NFT 地板价点评与转推，非项目官号）, @notkaifx_（个人号，内容为免费 AI 工具/订阅薅羊毛分享，与加密打新无关）, @coven_xx（个人号，转发他人 mint 信息与个人 mint 记录，非项目官号）, @holdcomp（官号已 mint out 并上线交易，非极早期仍可参与项目）, @rybinfx（个人艺术家号，Crawlers NFT 已上线 OpenSea 并进入领取/二级阶段，非极早期打新）, @polyester（已上线测试网且有大量产品迭代，属成熟DEX非极早期打新）, @tenoninfra（稳定币支付基础设施，非打新发射台且无代币发行预告）, @amiasmg（QED投资人个人号，非项目官号）, @lakzonevn（第三方NFT mint日历聚合号，非项目官号）, @QEDInvestors（传统VC机构号，非打新项目）, @Bakxys（LayerZero高管个人号，非项目官号）, @clanker_world（已上线成熟代币发射平台，非极早期）, @LayerZero_Labs（LayerZero官方机构号，已发币成熟项目）, @bulktrade（BULK 已上线的永续/现货交易平台，产品成熟并运行交易奖励活动，非极早期，不在收录范围。）, @risextrade（RISEx 是 Galaxy 支持、已上线的永续交易平台，产品与代币均已运行，非极早期。）, @blakecduncan（个人账号（Alchemy 工程师），非项目官号，不予收录。）, @QFEX（QFEX 已上线运行的 24/7 永续合约交易所，产品成熟且活跃，非极早期。）, @popdex_（PopDEX 已上线的永续 DEX，运行交易杯与大使计划，未开盘，非极早期。）, @LoopScale（Loopscale 已上线的订单簿信贷市场，产品成熟运行中，非极早期项目。）, @HalseyHuth（个人账号（Moonpay/PayBox 员工），非项目官号，不予收录。）, @nabimining（NABI 是 iOS 放置挖矿游戏，属游戏类，规则明确游戏不收。）, @PayBox（PayBox 是已上线的 AI Agent 钱包基础设施，产品成熟，非极早期打新项目。）, @kleffew94（个人账号（x402 联合作者、前 Coinbase），非项目官号，不予收录。）, @caleb_banister（LayerZero Labs 联合创始人个人号，仅零散日常推文，无任何新项目或可参与打新预告。）, @arilitan（前 LayerZero COO 个人号，几乎全为转推，近年无项目预告与可参与机会。）, @omniriskio（AI 风控分析内容号，推文为交易风险科普文案，无任何 mint/预售/发射预告，不可参与。）, @J72MeDia（足球集锦剪辑媒体号，与加密打新完全无关。）
- 404/失效 (1): @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3539)：ufNext=329, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['Elysium']
