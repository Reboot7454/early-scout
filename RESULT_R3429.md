# RESULT R3429

- 时间：2026-12-24 14:28 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 156（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 115.429 -> 115.427 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 2, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1063 -> 1113 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=71 nonNft=69 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=56)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=392, bytes=2940912)

## 新收录 (2 张)

- goantum｜Goantum｜@Goantum｜打新｜focus:false｜links.x=https://x.com/Goantum｜这是项目官号，仍极早期且处于可参与的 mint 窗口。推文确认 Goantum 已在 X Layer 开盘，mint 持续至 Dec 25 05:53 UTC，属于具体的 NFT 或代币首发。
- selimtokenf9c｜Selim Token (SLM)｜@Selimtokenf9c｜打新｜focus:false｜links.x=https://x.com/Selimtokenf9c｜官号活跃的 BNB Chain 新项目，2026-11 建号、预售进行中且 KYC、挖矿、节点均可参与，属极早期可参与。

## 观察 / 拒绝

- watch (3): @rybinfx（这是艺术家个人官号，24 日起 3 天内可领取 egg，属于互动艺术 NFT 的提前预热活动，并非代币打新；账号 2019 年创建，项目也已运行多时。）, @doughpools（项目官方账号在 12-08 创建，仍极早，staking、LP farming 和 Agents 均可参与，但 $DOUGH 已发币上线交易，按规则暂列观察。）, @dogcowCLARUS（官号在 12-23 创建，仍极早期，但 $CLARUS 已公布 CA、上线 dexscreener 并可直接买入，命中「已发币上线不收」，因此列观察。）
- reject (29): @0xZhuya（这是中文量化分析 KOL 个人号，发的是频道推广和行情观点，并非项目官方账号。）, @rocketinspirit（这是分析师或 KOL 账号，内容主要是评论 Quotrons404 NFT 与 ink 生态，并非项目方官号。）, @fvckingdegen（这是动画师或 KOL 个人号，只在推文中零散押注 ink 链 meme 代币，并非项目官方账号。）, @Official_Axil（这是 RWA 消费信贷金库产品，APT 已在 Binance Wallet 上线运行，属于成熟收益类产品，并非极早期打新。）, @max_romana（这是 AI 视频创作者，简介明确写着「NO cryptos」，与加密打新完全无关。）, @merscovsol（该账号只发布 MERS-CoV 疫情新闻科普，没有任何加密项目或代币信息。）, @maestrobots（老牌交易机器人，2021年创建，已上线多链产品，非极早期打新。）, @OpenUncensored（无代币发行或打新动作，属 AI API 服务商，非打新标的。）, @unseendotmoney（已发币 $UNSEEN 并上线交易，属已上线老项目。）, @refuselessai（AI API 服务商，无代币或打新动作。）, @pocketcoded（仅一条旧推文，为 @pocketappx 吉祥物号，无项目发行。）, @silkcompute（AI API 服务商，无代币或打新动作。）, @OrcaRouter（AI 网关服务商，无代币或打新动作。）, @aimlapi（2024年创建的老牌 AI API 服务商，无代币或打新动作。）, @Anonrouterai（AI API 服务商，无代币或打新动作。）, @Oathbreakerai（AI API 服务商，无代币或打新动作。）, @NoSafeAI（AI API 聚合服务，非链上打新项目，无代币或发射计划。）, @crowllmapi（AI 模型 API 聚合平台，无代币发行或 mint 计划。）, @AstoriasAi（无审查 AI API 服务，无代币或 mint 计划。）, @AskMorse（私有 AI API 服务，无代币或 mint 计划。）, @SOCKETProtocol（老牌跨链路由基础设施，2021 年项目，非极早期。）, @RouterHubSI（无审查 AI API 聚合，无代币或 mint 计划。）, @uncensoredlabs0（无审查 AI API 服务，无代币或 mint 计划。）, @LyberAI（无审查 AI 模型托管 API，无代币或 mint 计划。）, @hinokisecurity（安全研究/漏洞情报账号，无代币或 mint 计划。）, @mayan（老牌跨链桥项目，2022 年成立，非极早期。）, @TacBuild（TAC 为 2024 年已上线公链，主网与 $TAC 已运行并完成兑换，属已发布老项目的基础设施，非极早期打新。）, @nodemonkes（2023 年比特币 Ordinals 老项目、10k 系列已全部铸造完成，无新发行或参与口，属已上线老项目。）, @OrcaCyberHQ（OrcaRouter 旗下 AI API/模型业务号（5 万粉、2026-05 建号），属 AI 基础设施，无代币发行或打新可参与动作。）
- 404/失效 (2): @particxle, @silkcompu
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3430)：ufNext=1113, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['打新']
