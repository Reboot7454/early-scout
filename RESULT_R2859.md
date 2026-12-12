# RESULT R2859

- 时间：2026-12-12 16:01 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 154（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 4.861 -> 4.699 | spendUsdEst≈0.1520
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": ["Skeletons (@skeletonsRh) · 18:00 CST"]}
- ufCursor: 616 -> 666 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=45 nonNft=41 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=58)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=430, bytes=3027221)

## 新收录 (2 张)

- gpufy-rh｜Gpufy｜@Gpufy_RH｜挖矿｜focus:false｜links.x=https://x.com/Gpufy_RH｜Robinhood Chain上可验证GPU算力挖矿项目，极早期且已开放参与
- skeletonsrh｜Skeletons｜@skeletonsRh｜打新｜focus:false｜links.x=https://x.com/skeletonsRh｜官号自行确认 12/12 10:00 UTC 在 OpenSea 免费 mint 700 枚骷髅 NFT，极早期账号且仍可通过 GTD 申请参与。

## 观察 / 拒绝

- watch (3): @galenlowkey（极早期隐身builder阐述高杠杆链上永续场，但无项目名/官网及参与入口）, @hypecastsocial（Elysium社交项目仅1条推文链接文章，无明确部署/测试网信息）, @ZeroKnownHQ（极早期官号，主为安全基建但预告$ZKN v2自有工厂发币，值得观察代币动作。）
- reject (29): @Hector001X（NFT交易类KOL，非项目官号，无任何打新/发射动作）, @morenatiyahh（拉各斯艺术家个人号，与加密打新无关）, @yaowenjiaozi_（社群CM/博主KOL，非项目官号，仅评述他人项目）, @openface_ai（开源AI模型归档基础设施，官号明确no token，非打新）, @CalypsoMeme（已在Solana pump.fun发币上线并上DEXScreener，非早期可参与）, @IMDK312（交易型KOL，晒他人代币涨幅与叙事，非项目官号）, @ittaia（分布式算法学者个人号，发密码学博客，非项目）, @Graham_008（KOL个人号，主要为$PAYAI站台体验帖，非项目官号）, @Mcatxmr（已在Stonkfun发币上线的meme，非早期可参与）, @BreathOfEstova（已上线公测的像素MMORPG游戏，非打新项目）, @crypto_ninjas（加密新闻媒体号，仅科普CAS20标准，非项目方）, @playcambria（MMO游戏代币$RSGP已上线交易，非极早期）, @Qsantabald（$QSANTA meme代币已在Starknet发行上线，非极早期）, @hodlquizapp（比特币知识问答App，非打新项目）, @0xLatencyZero（链上研究/alpha newsletter媒体号，非项目方）, @Dogepay_DRC20（DRC-20代币$DPAY已发行多年，老项目）, @DragonXchain（PoW隐私币$DRGX已运行4年并完成减半，老项目）, @rwaperp（已上线运营的RWA永续DEX，进reduce-only收尾，非极早期可参与打新。）, @CHIBESTJP（个人推广号，发Aivon挖矿App邀请码带referral，非项目官号。）, @RogueInfra（已运行的Zcash矿池基础设施，正挖出区块，非早期打新。）, @flarememecoins（Flare生态独立表情币查核/研究号，非项目官号亦无发行。）, @newonpolsia（平台播报新用户应用的机器feed，非代币或打新项目。）, @OndoPerps（已上线运营的股票永续平台，可直接交易，非极早期打新。）, @Firelightfi（已上线DeFi保险协议，约5000万美元承保规模，非早期打新。）, @ConnorSullie（Firelight高管个人号，分享见解，个人号不收录。）, @CoreWeave（美股上市的AI云厂商，非加密打新项目。）, @FortySaidIt（该账号是 Rainbet 赌博推广与段子视频号，并非项目官号，也不是打新标的。）, @STARKPerps（$STARKPERPS 代币已在 STARKPad 发射并上线 DEXscreener，属已发币上线项目，按规不收。）, @FindleysFinance（美股与理财内容 KOL，无代币发行或打新动作，属内容号不收。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R2860)：ufNext=666, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['打新']
