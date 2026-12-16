# RESULT R3067

- 时间：2026-12-17 00:59 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 150（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 147.626 -> 147.461 | spendUsdEst≈0.1480
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1665 -> 1715 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=70 nonNft=53 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=55)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=413, bytes=2880036)

## 新收录 (1 张)

- e4-xyz｜e4｜@e4_xyz｜打新｜focus:false｜links.x=https://x.com/e4_xyz｜官号明确公告 Q1'27 Fair-launch 与 docs，团队为 Lighter 创始工程师+前 IG 高管，极早期仍可跟进

## 观察 / 拒绝

- watch (3): @MRMARKETETH（官号 0 推文，仅简介提及交易 ETH 并烧毁 $MRMKT，无任何预告或参与入口，先列观察）, @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: DogeOS上极早期发射台，官号预告可创建交易代币，仍可参与。）, @RainBridge_X（比特币RGB生态跨链桥基础设施，官号极早期(testnet已演示)但无代币发行，基础设施类暂不建卡，列观察。）
- reject (30): @swissjack888（个人KOL号，20 条全为转推、无原创，无项目官号定位与打新预告）, @KambingBasih（个人 Meteora DLMM 晒单号，非项目官号，无代币首发或参与入口）, @grayai（AI 推理市场产品已正式上线（Gray is live），属基础设施且已开盘，无早期打新入口）, @ric0seq（个人 VC 投资人账号（@pointninecap），非项目官号，无打新或发行预告）, @mecalor0x（NFT KOL 个人号，仅点评他人 mint，非项目官方账号）, @lukeigel（个人号，发布的是 Kino/模型评测等 AI 工具内容，非项目官号也非打新）, @mak1111222（个人号做私钥马赛克悬赏社会实验，非项目官号，无打新或发行）, @DanAkarca（个人创始人号发布 Arbor，但 Arbor 属 CallosumAI 而非本官号，按规则个人号不收）, @SpiderPool_com（老牌矿池，已运营多年并推进美股合并，非极早期可参与项目。）, @OctoPeepsNFTs（2022年老NFT项目，新系列仅预告2027年，非极早期。）, @Cuverseofficial（比特币矿机托管销售服务，非打新/发射台项目。）, @crypto_ninjas（新闻研究媒体号，非项目官号。）, @MetaDAOProject（2023年老项目，已上线多轮ICO，非极早期。）, @UnityLabs_Tech（区块链开发与SaaS公司，非打新项目。）, @Aether_base（已上线Chrome商店并已发$AETHER代币，非极早期。）, @RugBusterAI（Solana rug检查工具，已上线，非打新项目。）, @NftNoss（2022年老NFT项目，近期无新发行预告。）, @ZombabieZ_nft（这是2022年就在Solana上线NFT的老项目，mint早已结束，近一个月只有周边促销和免费小游戏。）, @Companeons（这是2024年项目且已进入Phase 2涨价预售；最新官推停在9-30，没有近期更新，因此不算极早期。）, @repponet（项目已在Base发币并持续回购销毁，AI评估和推理产品均已上线运营，属于成熟阶段而非打新。）, @solskypilots（这是2024年Solana NFT老项目，mint长期开放；推文多为模板化GM/GN互动，没有新开盘预告。）, @OnchainBridges（这是2022年成立的NFT/RWA互操作基础设施项目，没有任何mint、预售或代币首发动作，属于基础设施不收。）, @UniFy_io（这是2023年的D-commerce/发射台平台，官号原创仅2条且最新停在8月，几乎只转推，不是极早期也不会开盘。）, @perptools（DEXTools官方永续DEX，已上线并做Season 2积分活动，属于成熟运营产品而非打新。）, @GoatzNFT_（2022年老NFT项目，当前只有四周年抽奖与VeChain迁移公告，没有新mint或新系列。）, @ShiniRealms（这是2023年老NFT项目，官网mint页仍在但近期推文全是giveaway与中奖公布，无新开盘预告。）, @TheChillBugs（项目于2026年已发行NFT并已在11月发放持有者分红，当前只有第三方Dust Bunnies联动GTD和游戏测试招募，非极早期mint。）, @fox_goblin（2025年已上线NFT项目，当前为二次mint会话，非极早期，不符合新收录门槛。）, @The_Life_Bomb（Solana链上已上线的Move2Earn游戏，市场与token已运行，属游戏类不收。）, @GlitchcraftSa（2022年老牌NFT/游戏工作室，GlitchKidz已mint进行中，非极早期且带游戏属性不收。）
- 404/失效 (1): @javapowercoffee
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3068)：ufNext=1715, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['GO盘']
