# RESULT R3573

- 时间：2026-12-27 17:16 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 144（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 112.871 -> 112.866 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2029 -> 2079 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=29 nonNft=28 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=44)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=4 | dsFallback=false
- docsSynced: true (candidates=405, bytes=2983876)

## 新收录 (2 张)

- world-of-squeak｜Squeak! 🩷｜@World_of_Squeak｜打新｜focus:false｜links.x=https://x.com/World_of_Squeak｜官号确认NFT mint在Robinhood Chain即将开启、GTD按供给分配仍可参与，属极早期可参与打新。
- zerliq｜Zerliq｜@zerliq｜台子/Meme｜focus:false｜links.x=https://x.com/zerliq｜Solana 上极早期代币发射台，官号持续更新发行流程与费率并预告 Reward 发行等新功能，仍可参与。

## 观察 / 拒绝

- watch (1): @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: DogeOS 上极早期模块化代币发射台，官号确认测试网已全面开放、可创建并交易代币，仍可参与。）
- reject (31): @123_capital（量化做市商研究号，发BTC订单簿分析，非打新项目。）, @KarstenPalmer（个人开发者号，做字体与AI检测工具，非加密打新项目。）, @navirafun（Solana P2E游戏且已发币上线（$NVR），游戏类不收。）, @minocraft_app（2023年老游戏项目、已上线并有MINO代币，游戏类不收。）, @Bloxbroker（已运行的分红机制代币，持币者在领费且圣诞harvest已结束，非极早期新开盘。）, @Prius633372（NFT KOL和抽奖主办个人号，非项目官方发行账号。）, @therealturch（Stripe员工个人号，讨论稳定币卡业务与餐厅清单。）, @Money_1Dollar（$1 memecoin社区号，代币已上线多年并上CEX，非极早期。）, @FardeemM（个人号，讨论AI工具与生活话题，虽有trybehold链接但无官方打新预告。）, @paskywallet（Passkey 钱包产品已上线且已挂 CA（...pump），属已发币工具类，非极早期打新。）, @voutwallet（BTC RGB 钱包产品已主网运行并有 Launchpad 功能，属已上线工具/基础设施，非新开盘机会。）, @unseendotmoney（隐私交易协议已上线运行四周、成交 2200 万美元并已销毁代币，非极早期可参与项目。）, @EaglyFi（Hyperliquid 自营交易公司（prop firm）已运营并发放点数奖励，属既有交易产品，非极早期打新。）, @epayelysium（$EPAY 已于 12-22 迁移至 Uniswap v4 上线交易，属已发币上线项目。）, @RaccooonForge（个人开发者号，内容为 TapeCircle/TapeGit 开发日志，非项目官方打新官号。）, @upochtech（AI agent 检查点/恢复基础设施，已在主网运行并公布代币 CA，属已发币的基础设施项目。）, @web3lgx（TapeOut 生态资讯类 KOL 个人号，做日报转述而非项目官方发布，不收。）, @maksimmoon（这是 Dogecoin/DogeOS 生态的个人号（非项目官号），推文都是 $DOGE 行情与梗图、小游戏宣传，没有极早期新盘预告，也没有可参与的发射动作。）, @Ingalandia（这是 Starknet 生态个人 KOL 与观点号，推文仅为 L1 签名方案、宏观等科普长文，没有项目自身的发行或参与动作。）, @0xfilter8（这是以链上艺术家身份长期运营的个人号（OnChainHoodies/ArtPocket/HoodPocket 硬件），并非极早期新发行项目官号。）, @hodl2013（$HODL 已经发行并在 Solana 上线交易（有合约地址），属于已发币上线项目，不符合极早期条件。）, @spockwoz（这是创始人个人号，项目官方推特是 @corpus_protocol；其 $CORPUS 锁仓竞拍属于既有代币的运营动作，并非极早期首发。）, @EMPEROR158519（这是 TapeOut 社区个人分析号，主要转发与写活动感言，不是项目官方推特，也没有极早期发射信息。）, @0xOmnia（这是 Kinetiq/Elysium 生态的超大个人 KOL 号（2.8 万关注），推文是生态评论与转发，不是项目官方推特，也没有可参与的新发行动作。）, @xing8047（这是 TapeOut 社区的个人中文号，原创仅 3 条且为闲聊与转发，不是项目官方推特，也没有极早期预告。）, @0x_in4nn（这是 TapeOut、$BEM 生态的个人宣传号，$BEM 已发行，账号并不是项目官方推特，也没有新盘预告。）, @TokyoFuturo（项目已经在 Robinhood Chain 上线代币，并持续运行每日工作流（有合约地址和公开数据），属于已发币上线项目，不是极早期打新。）, @Lansfordlive（Robinhood Chain 上的 AI 算力/收益兑换工具，属基础设施类产品，非打新发射或可参与早期额度。）, @longbowlend（Robinhood Chain 借贷协议，已上线运营，属 DeFi 基础设施，非极早期打新。）, @tradewithSeer（Agentic 交易/预测市场产品，已上线运行，属交易基础设施，非极早期打新。）, @ClaudeusApp（Robinhood Chain 上股票代币套利引擎，已上线工具，属基础设施，非极早期打新。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3574)：ufNext=2079, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['Elysium']
