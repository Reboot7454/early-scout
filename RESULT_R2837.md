# RESULT R2837

- 时间：2026-12-12 05:13 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 94（SmartFollow 18、UF 批量 0 次覆盖 50 号、Must 0、ThinWatch 批量 0、六薄栏独立 KW 0、五核心栏 KW 0、Mentions 0 + 候选复核 60）
- GetXAPI: balance_total 8.671 -> 8.575 | spendUsdEst≈0.0920
- smartFollow: {"calls": 18, "newHits": 1, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2633 -> 2683 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=25 nonNft=24 | keywordSentToDs=20 | nonKwSentToDs=10 (probed=44)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 | dsFallback=false
- docsSynced: true (candidates=425, bytes=3107457)

## 新收录 (1 张)

- thehivemindos｜HivemindOS / AgentPad｜@TheHivemindOS｜台子/Meme｜focus:false｜links.x=https://x.com/TheHivemindOS｜官号预告 AgentPad 智能体代币发射台即将上线 Base，首批自主 agent 明日 onchain 验证，仍可参与。

## 观察 / 拒绝

- watch (4): @foryoustd（艺术家个人号转述 Amadeus 的 Wolf Gang 免费 mint 预告，非该项目官方推特，且属第三方提及）, @Rzndao（Robinhood Chain NFT 免费 mint 的 GTD/WL 抽奖聚合号，非单一项目官方）, @fdnlabs（极早期空号（0 推、24 关注者），仅简介定位 Frontier Prediction，无任何预告或参与入口）, @OrdiLinkTrade（官方账号极新且在持续发布产品进展，但暂无代币或铸造入口可参与，因此列为观察。）
- reject (25): @kaleb0147（Space 主持类个人 KOL 号，转推为主、仅一条 AI 项目解读，非项目官方）, @woodiesfnf（极早期 Solana meme 喊单/交易群账号，无任何项目 mint 或上线预告，非项目官方）, @HateVcee（个人生活号，脏话内容、无任何项目或打新信号）, @mimoanon（个人号，借贷/杠杆买 LTC 的喊单内容，非项目官方、无打新）, @TAIKY0KU（NFT 收藏类个人 KOL 号，讨论二级收藏，非项目官方、无参与机会）, @S0nny_CrOckett（Bitcoin/Ordinals 收藏类个人号，讨论二级藏品，非项目官方）, @BagelJean7（个人 KOL 号，就职于 @variational_io，内容为行业评论，非独立项目官方）, @BreathOfEstova（已在 Monad 公测上线的像素 MMORPG 游戏，属游戏类不予收录。）, @crypto_ninjas（纯新闻/研究媒体号，仅播报 CAS20 等资讯，非项目官号。）, @trnchfun（已在 Robinhood Chain 与 Elysium 上线的交易终端工具，基础设施类不收。）, @QMSNetwork（抗量子 L1 公链，Testnet 2 已上线，基础设施类不收。）, @KlieoAgent（已上线 9 链的代币安全检测工具，基础设施类且无代币首发参与点。）, @Dogepay_DRC20（2023 年即发的 DRC-20 老代币项目，已有 $DPAY 流通，非极早期。）, @OndoPerps（Ondo 旗下已上线的股票/ETF 永续合约产品，成熟非极早期。）, @SocketAi（CrypticPump 及 $ASK 代币已发币流通，非极早期打新。）, @TrinaVerse（个人建设者/Space 主持号，非项目官号，不收录。）, @King_Memento（个人交易KOL喊单，不是项目官方账号，也没有可参与的新盘。）, @xing8047（中文个人推广号，带邀请码拉新 TapeOut，不是项目官号。）, @DX_VAI_（个人KOL推广号，替 $BEM、$CON 做内容宣传，不属于项目官号。）, @ForceDBK（个人行情分析号，发布BTC、矿工和图表数据，不是项目方账号。）, @EMPEROR158519（TapeOut 社区个人号，只是预告「将发视频」，不是项目官号。）, @blmario669（中文加密/AI内容博主，做的是行业点评，不是项目方官号。）, @digijointz（个人NFT艺术家与推广号，转发别人的LaunchMyNFT铸造和 $BATH，不是自有官号。）, @GoodDayBitcoin（比特币资讯与Space节目号，媒体属性，没有打新标的。）, @xlayer（0推文0关注的空号，无法确认是X Layer官方账号或任何新项目。）
- 404/失效 (1): @Kaleb
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R2838)：ufNext=2683, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['GO盘']
