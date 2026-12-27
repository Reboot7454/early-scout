# RESULT R3580

- 时间：2026-12-27 20:46 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 143（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 112.689 -> 112.688 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 1, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2379 -> 2429 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=59 nonNft=57 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=43)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=404, bytes=2983740)

## 新收录 (4 张)

- uselayerpad｜LayerPad｜@UseLayerPad｜台子/Meme｜focus:false｜links.x=https://x.com/UseLayerPad｜X Layer 上的极早期发射台官号，支持用 Solana 钱包和原生代币直接发币，仍可参与。
- qfairlaunchpad｜QFair｜@QFairLaunchpad｜台子/Meme｜focus:false｜links.x=https://x.com/QFairLaunchpad｜BNB Chain 基于 Flap 的后量子(ML-DSA-65)公平发射台，官号极早期且 $QFAIR 刚上线可参与质押。
- xlayerpad｜X Layer Pad｜@xlayerpad｜台子/Meme｜focus:false｜links.x=https://x.com/xlayerpad｜X Layer 生态极早期 launchpad 官号（仅 3 推），平台已可发币参与
- qorbitdotfun｜QORBIT｜@qorbitdotfun｜台子/Meme｜focus:false｜links.x=https://x.com/qorbitdotfun｜BSC 后量子签名代币发射台官号极早期（4 推/4 粉），符合 CAS20 类早台子收录

## 观察 / 拒绝

- watch (5): @Im0x24（NFT alpha caller，分发多个极早期 NFT 的 GTD 名额，可作线索但非项目官号）, @0xKnownxd（NFT 内容写手列出 2027 早期免 mint 项目清单，可作线索但非项目官号）, @degenora_（极早期浏览器多人游戏官号（有独立官网），属游戏类暂不建卡但持续观察）, @ArcanusNetwork（极早期隐私协议官号且有独立官网，但当前仅有 Arc/Circle grant 进展，无明确参与入口）, @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: DogeOS 上的模块化代币发射台官号，测试网已全面开放、可直接发币参与，仍处极早期。）
- reject (25): @jconorgrogan（个人链上分析师号，非项目官号，无任何发行或参与入口）, @RemiDaking（NFT 社区个人号，讨论已 mint 完的项目，非项目官号）, @Money_1Dollar（Solana 上 $1 meme 币的宣传号，早已上线并登榜，非极早期）, @KarstenPalmer（AI 工具开发者个人号，与加密打新无关）, @FardeemM（AI/开发工具方向个人号，无加密发行或参与线索）, @zkpawky（Doodles 社区个人号，无项目发射或参与线索）, @miningunivers3（这是挖矿项目测评/资讯搬运的 KOL 账号，发布内容均为第三方手机挖矿项目介绍，并非项目自身官号。）, @paskywallet（Passkey 自托管钱包，且 bio 已公布 pump 代币 CA，属于已发币上线的钱包工具，不属于打新。）, @amiasmg（QED Investors 合伙人的个人账号，仅发推文，没有项目官号和打新信息。）, @voutwallet（这是长期上线的比特币 RGB 钱包，内置发币功能已可用，属于成熟工具类项目，不是极早期打新。）, @unseendotmoney（项目已上线 4 周、私密交易量 2200 万美元并已销毁代币，属于已发币上线的产品，并非极早期打新。）, @QEDInvestors（这是老牌 fintech 风投机构官号，内容为行业报告与投资话题，无任何发行或打新。）, @EaglyFi（这是 Hyperliquid 上的自营交易/道具公司平台，新版已上线并运行积分奖励，属于成熟交易平台，并非打新。）, @Bakxys（LayerZero CBO 个人号，ATLAS 已上线，非仍可参与的极早期打新）, @epayelysium（$EPAY 已于 12-22 迁移上 Uniswap v4 交易，属已发币上线，非极早期）, @LayerZero_Labs（LayerZero 主体现货项目大号，仅发 ZRO 增持公告，非打新）, @blakecduncan（Alchemy 工程师个人号，讨论智能账户/以太坊升级，非项目官号）, @LoopScale（Solana 借贷协议成熟运营号（36k 粉、2021 建号），非极早期打新）, @HalseyHuth（个人号（Moonpay/PayBox 团队成员），内容为 AI/x402 观点，无项目发射）, @PayBox（AI Agent 钱包已上线多端（45k 粉），成熟产品而非极早期打新）, @kleffew94（个人号（x402 共同作者），内容为 agent 界面/工具观点，非项目官号）, @caleb_banister（LayerZero 联合创始人个人号，推文为闲聊与转发，无任何新项目预告或早期参与口。）, @arilitan（前 LayerZero COO 个人号，178 天仅 2 条原创，与打新/发射无关。）, @extendedapp（Perp DEX 官方号，XTEN 已发币并进入空投签署与回购销毁阶段，非早期可参与。）, @omniriskio（AI 风控资讯号，推文为行情评论式文案，无任何 mint/预售或额度参与口径。）
- 404/失效 (1): @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3581)：ufNext=2429, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['挖矿']
