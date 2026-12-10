# RESULT R2789

- 时间：2026-12-11 04:07 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 144（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 17.055 -> 16.913 | spendUsdEst≈0.1420
- smartFollow: {"calls": 18, "newHits": 1, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 233 -> 283 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=52 nonNft=45 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=48)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=438, bytes=3439413)

## 新收录 (4 张)

- qompfun｜Qomp｜@qompfun｜台子/Meme｜focus:false｜links.x=https://x.com/qompfun｜Solana 无钱包发币台子，12 词自持+后量子签名，官号今日新建极早期可立即发币
- zeroetch｜ZeroETCH｜@zeroetch｜台子/Meme｜focus:false｜links.x=https://x.com/zeroetch｜自称 LayerZero 首个铭文协议，创世铭文申请开放中、仅 4 推极早期；LZ 未核验计台子
- quantumanimals｜Quantum Animals｜@QuantumAnimals｜打新｜focus:false｜links.x=https://x.com/QuantumAnimals｜BNB链1万枚NFT官号自宣免费mint且多阶段mint仍可参与，极早期打新。
- robinpumpxyz｜Robinpump｜@Robinpumpxyz｜台子/Meme｜focus:false｜links.x=https://x.com/Robinpumpxyz｜Robinhood/Base双链meme发射台，官号极早期(71粉)仍可参与。

## 观察 / 拒绝

- watch (1): @hapecorp（项目官方号但0推文，仅有官网与Discord入口，无任何预告或参与线索，无法确认仍可参与。）
- reject (29): @studwud（为链游项目 The Crypt 预告，游戏类不收，且为个人建设者号。）, @Tomooze_（个人号，时间线全为转推无原创内容，无具体项目与可参与线索。）, @longwoodlabs（GameFi 链游工作室，游戏类不收，且时间线全为转推。）, @YabThem（KOL/行情娱乐号，接广告推广，非项目官号也无打新可参与信息。）, @awettermann（个人交易观点号，非项目官推，无打新预告。）, @ClaryxAperture（$CLARYX 已发币并在DEX交易、持续回购销毁，属已上线项目，不符合极早期。）, @wyattlonergan（VanEck Ventures 投资人个人号，内容为投资披露，非项目官推。）, @alexmatthews95（BHDigitalAssets 风投个人号，内容为投资评论，非项目官推。）, @llamaintern（个人号，围绕 Yield Basis 协议评论，非项目官推也无打新预告。）, @wearejpegfrens（成品 NFT 集合已在 OpenSea 交易并办二级 Grail 拍卖，非极早期新盘）, @StealthOS_xyz（隐私钱包/交换产品预告 soon，属基础设施，暂无可参与的发币或铸造）, @longbowlend（Robinhood Chain 借贷协议已上线运行，非极早期打新）, @flarememecoins（Flare 迷因币数据核查工具，属分析/基础设施，非发币或铸造）, @HollowedNFT（NFT 已官宣 SOLD OUT 并转二级，非仍可参与的极早期）, @GldstnOnChain（链上指数基金/金库已上线运营，有 TVL 与营收，非极早期打新）, @Quotrons404（ERC-404 集合已多次二级成交并运行 xStocks 活动，非极早期新铸造）, @choplogsapp（波动率挖矿/Stock Logs 已上线且有销毁数据，非极早期打新）, @AFSAFETY（美国空军安全中心官方号，与加密打新无关。）, @DeVinci__Bot（机器人代币喊单信号工具，非极早期打新/发射项目本体。）, @NoosProtocol（NOOS代币已上线并有每日排放与销毁，属成熟项目非极早期。）, @ixsfinance（$IXS代币2021年起已运营，Robinhood链上RWA收益为成熟项目迭代。）, @paint_swap（Paintswap为2021年老项目，NFT市场重启预告非极早期新打新。）, @UpochTech（自主Agent检查点/恢复类基础设施工具，已发CA，非打新标的。）, @HeyResearch（安全审计研究机构，工具/研究型非发行打新项目。）, @baltexio（Baltex为2025年起运营的私密跨链兑换工具，产品成熟非极早期。）, @perpsiumspace（Elysium 上 Hyperliquid 生态的 perp 交易工具，代币 $PERPSIUM 已上线，属基础设施且非预售打新。）, @clanker_world（成熟代币发射台 Clanker，2024 年起运营、$CLANKER 早已上线，非极早期。）, @PHOENIXTRADE（Solana 成熟永续合约交易所 Phoenix，2023 年上线且已 live beta，非极早期。）, @stabledash（Stabledash 为加密访谈/播客媒体号，非项目发行方，媒体号不予收录。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R2790)：ufNext=283, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['打新']
