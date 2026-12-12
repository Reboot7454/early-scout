# RESULT R2852

- 时间：2026-12-12 12:31 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 149（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 6.051 -> 5.891 | spendUsdEst≈0.1470
- smartFollow: {"calls": 18, "newHits": 1, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 266 -> 316 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=58 nonNft=55 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=54)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=422, bytes=3036610)

## 新收录 (1 张)

- rentcoinpump｜RentCoin｜@RentCoinPump｜台子/Meme｜focus:false｜links.x=https://x.com/RentCoinPump｜今日新建官号，简介即 pump.fun 合约地址，全部原创为 $Rent Coin 梗图预热，极早期且仍可参与。

## 观察 / 拒绝

- watch (2): @xposuremarkets（有YZi Labs背书的极早期RWA交易产品官号，但暂无白名单/铸造等任何可参与入口，先列观察。）, @ZeroKnownHQ（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 官号极早期（关注47、注册2026-11），自建Robinhood Chain代币工厂并筹备自家$ZKN v2，自助API已开放仍可参与）
- reject (31): @kaleb0147（个人 KOL 号，4857 条推文多为转推与项目长文，不是项目官方号。）, @Hector001X（个人 NFT 玩家号，仅晒白名单申请与 GM 贴，非项目官方。）, @0xcastle_chain（Solana/Rust 安全审计师个人号，输出审计与行业观点，非发币项目。）, @stagedhappen（Dot（usedot.xyz）创始人个人号，产品已上线且 $DOT 已开放质押，非极早期。）, @bladethechamp（0 条原创、20 条转推的回复型 degen 号，无任何自有项目信息。）, @0xSunRun（个人号，主要评论 Bittensor 与 AI 主权话题，非项目官号。）, @lunar_vc（柏林 DeepTech 风投基金机构号，不是可参与的打新项目。）, @openface_ai（开源 AI 模型镜像项目，官号自述无公司无代币无产品，属基础设施。）, @AeoriDewa（个人号，主要在转推并参与抽奖，无自有项目。）, @BreathOfEstova（已上线公测的像素MMORPG游戏，属游戏类而非打新项目，规则明确不收。）, @MiningRabid（个人挖矿YouTuber与博客作者，非项目官方发行方，规则不收。）, @crypto_ninjas（新闻资讯媒体号，仅转载CAS20等标准新闻，非项目官号，规则不收。）, @playcambria（浏览器MMO游戏，$RSGP已于10月底上线并可交易，属已发币上线项目。）, @GOJIPOWER（Solana meme币已发行，账号现主要发宏观行情分析，属已发币上线项目。）, @Dogepay_DRC20（DRC-20老项目，$DPAY已流通多年，当前只是功能更新，非极早期打新。）, @brtfit（运动挖矿App已上线运营并办多场活动，属已上线项目，非极早期打新。）, @Cryptobegin_ner（印度加密科普博客/教程站，属媒体教育类，非项目官号，规则不收。）, @rwaperp（RWA永续合约平台已上线运营，且12月11日起进入reduce-only收缩期，非极早期打新。）, @LayerZero_Labs（LayerZero官方号，$ZRO早已上线，属成熟跨链基础设施，非极早期打新）, @caleb_banister（LayerZero联合创始人个人号，非项目官号，无打新属性）, @arilitan（个人号，前LayerZero COO，无项目预告与可参与动作）, @amiasmg（QED投资人个人号，非项目官号，无打新内容）, @QEDInvestors（风投机构官号，非极早期打新项目，不可参与）, @Bakxys（LayerZero CBO个人号，非项目官号，无打新动作）, @blakecduncan（个人号，Alchemy开发者，讨论政策与技术，非项目官号）, @LoopScale（已上线借贷协议，成熟项目，非极早期打新）, @HalseyHuth（个人号，PayBox/Moonpay开发者，非项目官号）, @PayBox（已上线多端产品，成熟项目，非极早期打新）, @flarememecoins（Flare链上数据查询/分析类账号，无自家代币发行、无mint或白名单等可参与入口）, @newonpolsia（Polsia平台的用户项目播报机器人，非加密代币发行，无链上参与入口）, @omniriskio（风险情报类营销账号，仅有泛泛鲸鱼/流动性文案，无代币、无mint、无参与入口）
- 404/失效 (4): @Kaleb, @kingprodi, @1, @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R2853)：ufNext=316, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['GO盘']
