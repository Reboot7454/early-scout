# RESULT R2858

- 时间：2026-12-12 15:31 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 143（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 2、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 5.027 -> 4.876 | spendUsdEst≈0.1410
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 566 -> 616 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=61 nonNft=55 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=49)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=433, bytes=3046415)

## 新收录 (0 张)

- 无新增收录

## 观察 / 拒绝

- watch (0): 无
- reject (34): @Hector001X（个人NFT玩家号，仅闲聊与申请他人白名单，非项目官号，无可参与打新）, @morenatiyahh（拉各斯模特/艺术家个人生活号，与加密打新无关）, @yaowenjiaozi_（中文KOL/CM个人号，转发他人项目与撸毛心得，非项目官号）, @openface_ai（开源AI模型归档项目，官号明确无代币无产品，无打新参与点）, @CalypsoMeme（$CALYPSO已在pump.fun发币上线，属已开盘meme，非早期可参与）, @IMDK312（加密交易/研究KOL个人号，晒他人代币涨幅，非项目官号）, @ittaia（分布式算法研究者个人号，发布密码学科普，与打新无关）, @Graham_008（个人交易号，谈论$PAYAI与AI代理，非项目官号）, @Mcatxmr（$MCAT已在Stonkfun发币上线，属已开盘meme，非早期可参与）, @Qepe_OnSol（$QEPE已给出合约地址并发币上线，属已开盘meme，非早期）, @1houssain3（个人 KOL 号，内容全是替 TapeOut/BEM 做视频宣传，并非项目官号，也没有自己的首发预告。）, @BreathOfEstova（Monad 上的像素 MMORPG，Public Alpha 已上线运营，属于游戏类且已开盘，不在收录范围。）, @0xLatencyZero（链上研究/alpha 资讯 newsletter 账号，内容是对他人项目的分析点评，非项目官号也无首发预告。）, @crypto_ninjas（加密新闻媒体站，只做 CAS20 等标准与行业新闻解读，按规则媒体号不收录。）, @playcambria（浏览器 MMO，$RSGP 已于 10 月上线并可在 OpenSea/MEXC 交易，属已发币上线的游戏项目。）, @Dogepay_DRC20（2023 年即存在的 DRC-20 老项目，代币与 DPAYMARKET 早已上线，不符合极早期门槛。）, @Gpufy_RH（Robinhood Chain 上可验证 GPU 算力基础设施，$GPUFY 已在主网产出并开放领取，属已上线基础设施/挖矿项目。）, @rwaperp（RWA 永续合约平台，产品已上线并进入 reduce-only 维护期，属成熟交易台子而非极早期打新。）, @DragonXchain（运行四年的 RandomX PoW 隐私链，刚完成减半、流通已过半，属老项目。）, @CHIBESTJP（个人号，专门替 Aivon、Goal Chain 等第三方手机挖矿 App 拉人头带邀请码，非项目官号。）, @RogueInfra（Zcash Equihash 矿池基础设施已上线运营，不属于极早期打新项目）, @LayerZero_Labs（LayerZero 官方号但 ZRO 早已发币上线，属老项目）, @caleb_banister（LayerZero 联创个人号，非项目官方账号）, @arilitan（LayerZero 前 COO 个人号，非项目官方账号）, @amiasmg（QED Investors 合伙人个人号，非项目官方账号）, @QEDInvestors（风投机构官号，非可参与的极早期打新项目）, @Bakxys（LayerZero CBO 个人号，非项目官方账号）, @blakecduncan（Alchemy 开发者个人号，非项目官方账号）, @LoopScale（Solana 借贷协议已上线运营多年，属老项目）, @HalseyHuth（MoonPay/PayBox 建设者个人号，非项目官方账号）, @PayBox（AI 代理钱包与支付基础设施，产品已上线 iOS/Android/桌面/网页，属于成熟产品，并非极早期打新项目。）, @ZeroKnownHQ（定位为 Robinhood Chain 上的代币安全基础设施/开发者 API 工具，属基础设施类，按规则不建打新卡。）, @flarememecoins（Flare 生态 meme 币核查与分析媒体号，只做链上追踪解读，并非项目方发币或发射台。）, @omniriskio（AI 加密风险情报分析号，输出叙事化内容，并非代币发行或发射台项目。）
- 404/失效 (1): @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R2859)：ufNext=616, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['Elysium']
