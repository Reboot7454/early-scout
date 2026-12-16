# RESULT R3066

- 时间：2026-12-17 00:33 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 154（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 147.804 -> 147.638 | spendUsdEst≈0.1520
- smartFollow: {"calls": 18, "newHits": 7, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1615 -> 1665 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=86 nonNft=69 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=59)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=414, bytes=2880875)

## 新收录 (2 张)

- folesterx｜Folester｜@FolesterX｜打新｜focus:false｜links.x=https://x.com/FolesterX｜官方号极早期，空投登记已开、TGE 前仍可参与，符合两条门槛
- revisedfun｜Revised｜@revisedfun｜台子/Meme｜focus:false｜links.x=https://x.com/revisedfun｜官号极早期（1 推文、4 粉）、官网已上线并自称基于 Meteora 发射，仍可参与

## 观察 / 拒绝

- watch (2): @MRMARKETETH（12/16 新建官号但 0 推文，仅 bio 自述，无任何官方公告或参与线索）, @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: DogeOS 上极早期发射台，官号预告并已开放社区，仍可参与。）
- reject (30): @julian_arcium（Arcium 联合创始人个人号，近 20 条全为转推，无项目官方预告）, @DanAkarca（CallosumAI 联创个人号，内容为 AI 芯片/算力基础设施，非加密打新）, @TheEzperiment（拉各斯线下音乐活动号，与加密无关）, @swissjack888（个人号，近 20 条全为转推，无项目与打新线索）, @CarinaLHong（Axiom Math 的 AI 数学研究个人号，非加密打新且无代币线索）, @grayai（AI 推理市场产品，无代币/链上线索，属基础设施不收）, @ric0seq（Point Nine 投资人的个人号，内容为行业评论，非项目官号）, @selay_wallet（Canton 生态钱包已上线运营，非极早期打新项目，属基础设施。）, @SpiderPool_com（老牌 BTC 矿池，已运营多年并推进美股合并，非极早期。）, @OctoPeepsNFTs（2022 年老 NFT 项目，已发币 $FATH，非极早期。）, @Cuverseofficial（BTC 矿机托管服务商，属挖矿基础设施，非打新。）, @crypto_ninjas（加密新闻媒体号，纯新闻解读，非项目官号。）, @MetaDAOProject（Solana 老牌募资平台，已运营多年，非极早期。）, @UnityLabs_Tech（区块链开发/SaaS 公司，非打新项目，内容为营销与 RWA 计划。）, @Aether_base（已上线 Chrome 扩展的钱包产品，已发 $AETHER，非极早期打新。）, @NftNoss（2022 年老 NFT 项目，近期无活动，非极早期。）, @ZombabieZ_nft（2022 年老 NFT 项目，官网 bio 已写 MINT LIVE，现推文只卖周边和免费小游戏，非极早期。）, @Companeons（2024 年项目且 Phase 2 预售已开、Phase 1 已铸约 2000 枚，非极早期仍可参与的新盘。）, @repponet（已发币上线（$REPPO 持续回购销毁）且为 AI 评估基础设施，属已运行产品，不是极早期打新。）, @solskypilots（2024 年 Solana NFT 项目且名称标注 MINT LIVE，近期推文全为 GM/GN 互动，非极早期。）, @OnchainBridges（2022 年 NFT 互操作合规基础设施，近期内容为 Spaces 与 RWA 评论，无新资产发行。）, @UniFy_io（2023 年 d-commerce 平台，最新原创停在 8 月且时间线多为转推，非极早期新发行。）, @perptools（DEXTools 官方永续合约 DEX，产品已上线并接入 LayerZero Atlas，Season 2 进行中，非极早期。）, @GoatzNFT_（2022 年老 NFT 项目，正过四周年庆，内容为旧 NFT 跨链迁移，非极早期。）, @LayerZero_Labs（LayerZero 官方实体号，仅发 $ZRO 财库增持声明，代币早已上线，非打新标的。）, @ShiniRealms（2023 年 NFT 项目，mint 页面早已开放，近期推文以抽奖与合作为主，非极早期。）, @caleb_banister（LayerZero 联合创始人个人号，无任何新项目预告或可参与机会，且 LayerZero 主项目早已发币上线。）, @TheChillBugs（NFT 已 mint 并有持仓者月度分润发放，属已上线项目，转发的 Dust Bunnies mint 也非自有项目。）, @arilitan（前 LayerZero COO 个人号，原创仅两条无任何打新预告，属个人号不收。）, @fox_goblin（NFT 项目已开至第二轮 mint、运营逾一年，非极早期；推文为问候与公益分享，无新发售官号预告。）
- 404/失效 (1): @javapowercoffee
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3067)：ufNext=1665, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['台子/Meme']
