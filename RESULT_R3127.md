# RESULT R3127

- 时间：2026-12-18 06:59 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 135（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 60）
- GetXAPI: balance_total 136.28 -> 136.134 | spendUsdEst≈0.1330
- smartFollow: {"calls": 18, "newHits": 1, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1548 -> 1598 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=28 nonNft=28 | keywordSentToDs=20 | nonKwSentToDs=10 (probed=43)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 | dsFallback=false
- docsSynced: true (candidates=432, bytes=2927646)

## 新收录 (3 张)

- earthmodded｜Earth (modded)｜@EarthModded｜打新｜focus:false｜links.x=https://x.com/EarthModded｜12-14 新建、fwing=1 的极早期官号，发布 1:1 世界/2.3 万亿代币预告视频并开放 Discord
- pourmarketsxyz｜Pour｜@pourmarketsxyz｜Elysium 生态｜focus:false｜links.x=https://x.com/pourmarketsxyz｜官方号自述 Pour 即将登陆 Elysium 发射台，公开 GitHub 提交与预告视频，仍处部署验证阶段可参与，符合两条新收录门槛（无具体钟点不影响）。
- bronk3r｜Bronker｜@Bronk3r｜台子/Meme｜focus:false｜links.x=https://x.com/Bronk3r｜官方推文确认 NFT 免费 mint、quest 等待名单开放，极早期仍可参与。

## 观察 / 拒绝

- watch (2): @orisondev（官推 0 条，仅有简介与官网 orison.dev，尚无任何 mint/预售或上线预告，列观察）, @SnsorXbt（个人 KOL/CM 号，非项目官号，为 @AlienatedRH 做 collab 时提及 OG/GTD free mint，仅第三方线索列观察）
- reject (25): @aperoaddotfun（Solana 游戏 MMO 已可玩且 $APEROAD 似已运行，官推 0 条无任何 mint/预售预告，游戏类不收）, @AgentBotega（AI Agent 话题评论号，无项目官网、mint 或预售预告，非发射主体）, @RealCashpig（个人艺术家/创始人号，内容为 NFT 抽奖与 mint party，非项目官号且非极早期打新）, @coopwrenn（InstaClaw 创始人个人号，内容为 AI Agent 基础设施与观点，无 mint/预售预告）, @Logan_Onchain（Web3 产品评测/媒体号，仅评论他人 waitlist，非项目官号）, @clipsbyaditi（播客视频剪辑个人号，无项目方或打新预告）, @kboysen（个人科技公关/播客主持人号，推文为日常观点，无任何加密打新预告）, @perptools（2024 年上线的永续 DEX 联盟产品，已正式运行并接入 LayerZero ATLAS，属已上线老项目而非极早期打新。）, @MynerBtcMining（代币已在 Solana/Raydium 上线流通并公开叫买，非极早期且宣传话术空泛、挂 2027 年上所承诺，风险极高。）, @davincigraph（2022 年起运营的 Hedera 工具平台，属老项目；新 Launchpad 仅在测试网，非极早期可参与打新。）, @crypto_ninjas（新闻媒体/科普聚合号，只做新闻转述与解读，非项目官方推特也无打新可参与动作。）, @DEFADE_（链上信号扫描工具已正式运营并售卖信号卡，属基础设施而非极早期打新项目，未在 Elysium 有具体部署。）, @ApyPulsePro（DeFi 收益数据与长文科普号，无项目发布或参与入口，属媒体/数据号非打新。）, @Divert_Security（网络安全反侦察公司账号，Web2 安全服务与研报为主，与加密打新无关。）, @DogiDrc20（2023 年 3 月发行的 Dogecoin 首个 DRC-20 老币，已上线流通且社群运营多年，非极早期。）, @EverValueCoin（2024 年已上线代币 EVA,日常发布金库收益日报与挖矿参观视频，属已发币成熟项目。）, @Icebergdotcash（项目已上线并持续运营，$ICE 已发币且有回购/RWA 账户，非极早期可参与打新。）, @DocumentingPRL（第三方 Pearl 数据/资讯记录号，非项目官号，无打新或 mint 预告。）, @unvault（老牌 NFT 市场/发射台，已完成多轮发行，非极早期新项目。）, @inscribenow_io（2023 年成立的 OG Ordinals 发射台，项目成熟，非极早期。）, @mempoolsurfer（个人开发者账号，非项目官号，hyperdrive 仅为技术工具无 mint/打新。）, @xing8047（个人 KOL/推广号，非项目官号，内容为 Tape 游戏拉新。）, @TryNoahAI（已上线 AI dApp 构建平台，10,000+ 项目、代币已上 CoinGecko，非极早期。）, @EMPEROR158519（个人分析师/社区成员账号，非 TapeOut 官号，无官方 mint 或预售。）, @xlayer（账号无推文、无简介、无官网，未见任何官方预告或可参与信息。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3128)：ufNext=1598, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['GO盘']
