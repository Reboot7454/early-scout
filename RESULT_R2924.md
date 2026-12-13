# RESULT R2924

- 时间：2026-12-14 00:32 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 135（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 34.264 -> 34.12 | spendUsdEst≈0.1330
- smartFollow: {"calls": 18, "newHits": 8, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 749 -> 799 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=66 nonNft=55 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=41)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=393, bytes=2850627)

## 新收录 (3 张)

- proveilrbh｜Proveil｜@ProveilRBH｜打新｜focus:false｜links.x=https://x.com/ProveilRBH｜官号 12-13 新建，仅 4 条推文，在 Robinhood Chain 上为 AI 推理计费层，$PRO 当天 TGE，仍属极早期可参与。
- veriqprotocol｜Veriq｜@veriqprotocol｜打新｜focus:false｜links.x=https://x.com/veriqprotocol｜官号 12-11 新建，面向 Robinhood Chain 提供后量子身份，合约与文档已部署，处于极早期。
- qswopfun｜Qswope｜@qswopfun｜打新｜focus:false｜links.x=https://x.com/qswopfun｜官号仅 2 条推文、50 粉，有独立官网与预告视频，属极早期官号预告，按铁律收录。

## 观察 / 拒绝

- watch (4): @sentry_exchange（Solana 永续市场在建，官号极早期但无代币、铸造或白名单入口，先观察。）, @DeVinci__Bot（其本质是喊单机器人，Launchpad 仅在 Robinhood Chain 测试网，先观察。）, @sentry_exchange（Solana 永续 DEX 产品开发中，官号仅说 more soon，无代币/打新预告。）, @meconemarkets（RWA 交易平台有 very soon 预告但无代币/打新细节，且融资背景成熟。）
- reject (24): @defloptensor（DePIN 算力基础设施，$deFLOP 已完成迁移上线，无打新窗口。）, @agentfloorworks（浏览器内 AI 员工产品，$AGFL 已发币，属产品/基础设施，非打新标的。）, @meconemarkets（账号已运作数月、501 推，属成规模 RWA 交易平台，非极早期。）, @HoodRichies（个人 KOL/NFT 玩家号，16k 推，内容为转推与抽奖，非项目官号。）, @TelcoinTAO（Telcoin 协会下属运营实体，老项目机构号，无早期打新窗口。）, @lanceyyan（个人账号，AI 对齐研究者日常发言，无项目发行信息。）, @abliondotai（后量子加密的 AI 推理产品官号，既无代币，也无任何 mint 或白名单入口，不是打新标的。）, @LayerZero_Labs（LayerZero 官方主体账号，$ZRO 早已上线，属于老项目，不收。）, @crypto_ninjas（加密新闻媒体号，只做资讯解读（含 CAS20 科普），按规则不收。）, @Zeustrade_XYZ（$ZEUS 已发币上线，且该号是 Elysium 永续合约项目，按规则排除。）, @lab（音乐厂牌账号，内容全是 NowPlaying，与加密无关，只是撞名。）, @trade_nyx（$NYX 已在 Montra 交易并进入 Phase 2，已过未开盘阶段。）, @caleb_banister（LayerZero 联创的个人账号，个人号不收。）, @CrawlScan_（持币门槛代币扫描器，代币早已上线，属于工具类，不是打新。）, @arilitan（前 LayerZero COO 个人号，个人账号不收。）, @agentfloorworks（AI 办公产品持续迭代更新，无代币/打新预告，属成熟产品号。）, @defloptensor（$deFLOP 已迁移上线，属已发币项目，非极早期。）, @HoodRichies（NFT 收藏者个人号，转推为主，非项目官号打新。）, @TelcoinTAO（成熟电信区块链协会运营号，无打新，属老项目。）, @lanceyyan（个人 KOL 号，讨论 AI 对齐，非项目官号。）, @blakecduncan（Alchemy 员工的个人账号，以个人观点/行业评论为主，并非项目官方发行账号）, @Stonkscopeonely（$SS 代币已公布 CA 并上线交易，已过极早期可参与窗口，属发币上线后项目）, @hamieverse（已运营多年的 TCG 卡牌游戏/IP 项目，规模成熟非极早期，且游戏类不收录）, @selfxyz（成熟隐私身份基础设施项目，服务 2000 万+ 用户，非极早期，基础设施类不收录）
- 404/失效 (3): @events, @nft, @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R2925)：ufNext=799, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['打新']
