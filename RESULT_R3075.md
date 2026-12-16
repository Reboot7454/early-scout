# RESULT R3075

- 时间：2026-12-17 04:58 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 146（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 146.097 -> 145.94 | spendUsdEst≈0.1440
- smartFollow: {"calls": 18, "newHits": 2, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2065 -> 2115 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=84 nonNft=80 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=51)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=417, bytes=2889550)

## 新收录 (5 张)

- ledgertrolls｜Ledger Trolls｜@LedgerTrolls｜台子/Meme｜focus:false｜links.x=https://x.com/LedgerTrolls｜极早期XRPL NFT官号已发预告，mint未开、可预约通知参与。
- yellowagentbsc｜Yellow Agents｜@yellowagentbsc｜打新｜focus:false｜links.x=https://x.com/yellowagentbsc｜BSC上AI-agent NFT极早期官号，前500钱包免费mint且候补名单开放。
- travix-fi｜Travix｜@Travix_fi｜台子/Meme｜focus:false｜links.x=https://x.com/Travix_fi｜官方推特，Monad 主网封闭测试刚开且公开发放邀请码仍可参与，属极早期可加入项目。
- hellotradeapp｜HelloTrade｜@hellotradeapp｜台子/Meme｜focus:false｜links.x=https://x.com/hellotradeapp｜官方推特，链上券商仍处私有 alpha、waitlist 开放可报名，属极早期仍可参与。
- unwindfi｜unwind｜@unwindfi｜台子/Meme｜focus:false｜links.x=https://x.com/unwindfi｜官方推特，Solana 上带永续的发射台刚上线、自述无代币且可任何钱包发起项目，极早期可参与。

## 观察 / 拒绝

- watch (3): @MRMARKETETH（极早期官号（tw=2）有官网与 $MRMKT 合约，但推文称代币已 live on Ethereum，属已发币上线，暂列观察。）, @flinttrade（Solana永续DEX刚进主网Closed Alpha并开放waitlist，但已上线且非极早期，列观察。）, @perptools（DEXTools 官方永续 DEX 已是成熟上线产品并进入第二季积分，非极早期新开盘。）
- reject (26): @31337___（已发币并挂 pump.fun 与 fomo 推荐链接，属已上线 meme 项目，非极早期打新。）, @bennbuilds（个人号（Ben Nowack，Reflect Orbital 创始人），非项目官号，且为太空镜基础设施。）, @swissjack888（官号原创 0 条、全为转推，无任何项目预告或自述，无法确认项目。）, @KambingBasih（内容为 Meteora DLMM 流动性做市收益分享，属个人交易/KOL 号，非项目官号。）, @julian_arcium（Arcium 联合创始人个人号，全为转推无原创，非项目官号。）, @thehollywood_1（内容为影视/情感短视频搬运，与加密打新无关。）, @fair_vc（Fair 为已发币（CA 已公布）的多智能体风投基金，属已上线老项目，非极早期打新。）, @AgentRack_work（AgentRack 为 AI 推理基础设施，且已公布代币合约并上 DexScreener，属基础设施+已发币，不收。）, @mnt_rushmore（个人号（高中生 Rushil Chopra），内容为青少年创业/黑客松，与加密打新无关。）, @SpiderPool_com（2014年就存在的老牌BTC矿池，已上市合并，非极早期打新项目。）, @crypto_ninjas（加密新闻媒体号，只做资讯解读，无项目或打新机会。）, @extendedapp（XTEN代币已上线并开启质押与回购销毁，项目已过打新阶段。）, @pacifica_fi（永续DEX已在Arbitrum主网上线并运营，非极早期未开盘项目。）, @OndoPerps（Ondo生态永续平台已正式交易并进入Season 2奖励期，早已过打新阶段。）, @dYdX（老牌去中心化衍生品协议，代币与链上体系成熟，非极早期项目。）, @edgeX_exchange（已上线并完成$EDGE空投与跟单交易活动，属于成熟运营项目。）, @tradeparagon（Paragon市场已在Hyperliquid运行并上线Power Perps，非未开盘早期项目。）, @popdex_（已上线运营三个月的永续DEX，有$1B+交易量与$2M+返还，属成熟项目非极早期。）, @papertrade_xyz（已上线并持续推送合约升级与市场开盘，属已发币/已上线项目。）, @risextrade（已上线运营、有RISE积分与多市场，属成熟项目。）, @PhoenixTrade（Solana上已上线运营的永续交易所，非极早期。）, @plether_fi（主网已上线并有费用分成，属已上线项目非极早期。）, @bulktrade（已上线运营的永续交易所，非极早期。）, @DecibelTrade（Aptos上已上线运营、$10B交易量，属成熟项目。）, @Poly_Perps（已上线运营的Polymarket永续产品，非极早期。）, @QFEX（已上线运营的永续交易所，非极早期。）
- 404/失效 (1): @YessahBlessahC
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3076)：ufNext=2115, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['挖矿']
