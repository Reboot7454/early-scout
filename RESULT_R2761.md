# RESULT R2761

- 时间：2026-12-10 14:33 CST
- 重叠检查：开跑 14:22 CST git pull：Already up to date（远端 main = 6d91dad）；无 _r2761* 目录、无其他轮次雷达流水线进程 → 无重叠，开跑 R2761。UF 只启动 1 个 uf_tweets 进程（未重复启动）。
- provider: getxapi（开跑 x_budget：共享 stored remaining 192 → mode tight / softCap 10 / minSpend 10 / silentCap 1；用付费 GetXAPI 按 ample 力度扫全栏。未调用共享 X 连接器，未申请审批，xBlocked=false。）
- xBlocked: false
- xReads: 293（共享 0 + GetXAPI 主扫 293：UF user/tweets 逐号 50、必盯 user/tweets 逐号 227、六薄栏独立 KW 6、核心栏 KW 5、薄栏 mentions 3（Starknet / Tape/电路 / GIWA）、其余 mentions 1（挖矿）、静号 1（打新 user-search "fair mint"））。另：关注图谱 70（本轮 14:22 CST 实跑）；候选复核 user/tweets 16 + user/info 16；账户查询 2。
- remainingBefore: 192（共享）；remaining: 192（共享，本轮未用）；mode: tight（共享）→ GetXAPI ample
- softCap 10 / minSpend 10；silentCap 1
- GetXAPI: 开跑 balance_total 22.422 → 收盘 22.027；本轮 spendUsdEst≈0.395（含关注图谱）。
- ufCursor: 1950 @zolkdotio → 1999 @Rumblehoodrh（50 号），next=2000 @SpeculaAgents；片内与薄栏必盯重叠 5 号（zolkdotio / PandalZero / MapaeGiwa / GetTroopers / ZeroPunksNFT），只在 UF 读一次 → 必盯 227 号
- laneReads: UF user/tweets 50（38 成功 / 12 个 404）；必盯 user/tweets 227（18 段；208 成功 / 19 个 404）；六薄栏独立 KW 6 全部跑到（LayerZero / Tape/电路 / GIWA / DogeEVM / BTC / Starknet）；核心栏 5（打新、挖矿、台子/Meme、GO盘、Elysium，含打新 kwCore）；薄栏 mentions Starknet / Tape/电路 / GIWA 3；其余 mentions 挖矿 1；静号 打新 user-search 1
- kwDeferred: []
- admissionRuleApplied: true（实际发送的筛选提示 _r2761_x/ds_prompt.json 经 python3 scripts/ensure_admission_rule.py 打印 admissionRuleApplied=true，「规则：」最前面为 ADMISSION_RULE.md 原文，含「没有具体 mint/预售钟点，不能因此不收录」；文案提示 _r2761_x/ds_copy_prompt.json 同样 admissionRuleApplied=true）
- enforceAdmissionAfterDs: true（DeepSeek 返回之后、写 data.json 之前运行 python3 scripts/enforce_admission_after_ds.py --decisions _r2761_x/ds_out_off.txt --evidence _r2761_x/review_info.json --evidence _r2761_x/review_tweets.json --library data.json --report _r2761_x/enforce_admission.json → candidates=16 overrides=0 overrideHandles=[]）

## 新收录（3 张，全部 打新，focus:false，links.x 已填）

- Nobodies（nobodies-rh，打新，@Nobodies_RH，Robinhood Chain）：官号原创帖 12-10 11:29 CST「second way in. HODL 1 @TheSuitedApes = GTD. suits optional. nobodies welcome. FREE MINT. ROBINHOOD CHAIN.」；12-09 20:19 CST「a pigeon asked how the whitelist works. HODL 5 @CCFF00club gets you GTD. HODL 1 @CCFF00club gets you FCFS. … FREE MINT on Robinhood Chain.」。来源：前轮第三方「Early NFT」列表（@weingfo）观察，R2713/R2714 记「无官号自述 → watch」→ 本轮官号自述升级
- The Shonen Saga (TSS)（the-shonen-saga，打新，@TheShonenSaga，Robinhood Chain）：官号原创帖 12-06 16:20 CST「Each one's got a story. 2,222 characters, all unique — one saga, coming soon on @RobinhoodApp」；12-08 14:00 CST「Our Discord is open. The first 200 to join get an OG spot.」。来源同上（前轮第三方列表观察升级）
- Hash Heads（hashheads，打新，@Hashheadss，Bitcoin Ordinals/量子安全）：官号原创帖 12-07 17:57 CST「6 layers. 1 Quantum Safe block hash. Every hash has a head. Whitelist open 👇」；12-10 14:09 CST「Vault your head is live, before the mint.」。来源同上（前轮第三方列表观察升级）
- 3 个官号均已追加进 meta.userFollowWatch.accounts 末尾（UF 游标不受影响）。

## watch / reject（R2760 观察名单按新门槛重新判断，本轮均重新拉取官号时间线）

- watch：@QwaddlePad（官号仅自我介绍 NFT launchpad/marketplace，基础设施）、@buisb_ai（CAS20 发射台，官号「We are here Waiting #CAS20」）、@GoblinVerseNFT（本轮复核仍 0 帖，仅 bio「Coming soon on Ethereum」）、@Holdryn（本轮复核仍 0 帖，仅 bio「3500 free mint … launching soon」）、@aevionlabs（工作室「Project 001 — Coming soon」）、@premonkeys（本轮复核仍 0 帖，仅 bio「Opening soon」→ DS watch，维持不建卡）、@quantumratsnft（关注图谱 big 新增；官号 12-10 14:13 CST 仅叙事帖「Been working on something … More soon」，bio「Coming On ?」）、@Mutro_nfts（Discord gap_15；官号 0 帖，仅 bio）、@gremlinzz_co 与 @StarkQuanta（第三方列表点名；GetXAPI 404，无法核实官号）
- reject：@sotto_privacy（关注图谱 smart 新增；官号「Sotto is live on Elysium」，隐私基础设施已上线）、@satsetchy（关注图谱 smart 新增；$SATS 已 bonded）、@ryfinite（X 打新栏第三方提及；2025 年老项目）

## ≤2h 窗口

- 本轮窗口 14:21–16:21 CST。
- 无新的官号确认 ≤2h 窗口（DS le2h []）。@drachenfly 12-10 14:13 CST「Public Mint is Live Now」属已通知的 DRACHENFLUG，不重复。Quantum Hood 20:00 CST、Hood Pixel Army 22:00 CST 均 >2h。

## silentAccounts

- ran: true（打新，scripts/silent_accounts.py plan --round 2761 → userQuery "fair mint"）
- GetXAPI user/search 返回 20 个用户；userName 规范化为 username 后 filter
- seen 20 / sentToReview 0 / admitted 0 / skipped 20（posts_unknown 20；老 launchpad / 个人号 / 空号）

## followGraph

- ran: true（本轮 14:22 CST 实际运行 python3 scripts/follow_graph_scan.py；对比底稿 _r2761_x/fg_baseline_snapshot_r2760close.json = R2760 收盘快照）
- newSmartFollows 4 / newBigFollowers 98
- 项目样候选核实：@sotto_privacy、@satsetchy、@quantumratsnft → admitted 0

## Discord 补漏

- discordRawDiff：已运行 python3 scripts/discord_raw_diff.py（pendingNotInLibrary=2310；收录后复跑仍 2310）
- 优先筛 alpha-1 / alpha-1-backup / smart-accounts-tracker；gap_* 与 a3_* 按关键词抽查
- 本轮从 Discord 已抓取内容收录 0 张（Discord 库外候选多为空号/个人号/已发币；@Mutro_nfts 官号 0 帖 → watch）
- raw/ 文件 mtime 全为 12-10 12:40 CST；最新消息 a3_1 12:26 CST → 无更新抓取 → discordPeekDeferred=true

## 软债

- www.canton.network 200；glazecorp.io 429；playground.token.works 200（14:22 CST 探测）→ cantonPadWatch / glazeWatch / tokenWorksPlaygroundWatch lastChecked 2026-12-10 14:32 CST

## 面板

- docsSynced: true（bash scripts/sync_docs_panel.sh，docs round=2761，added=3）
- meta.round 2761；meta.previousRound 2760；meta.newThisRound=[nobodies-rh, the-shonen-saga, hashheads]；meta.round2761Added 同；R2760 的 7 张卡 newThisRound=false
- meta.ufCursorR2761 写入（next 2000 @SpeculaAgents）；meta.silentNext=挖矿；meta.mentionsNext=["DogeEVM","LayerZero","BTC"]；meta.mentionsNextRest=["台子/Meme"]
- 写入前备份 _r2761_x/data_pre_apply_r2761.json

## notify

- notify: true（3 张真新收录）
- alertMessage:
```
【早期打新雷达 R2761】
本轮新收录 3 个：@Nobodies_RH（Robinhood Chain 免费 mint，白名单已公布）、@TheShonenSaga（Robinhood Chain coming soon，Discord OG 开放）、@Hashheadss（Bitcoin 量子安全 Ordinals，whitelist open，vault 已上线）。来源：前轮第三方列表观察 → 本轮官号自述预告，升级收录。
本轮无新的官号确认 ≤2h 开盘窗口（本轮窗口 14:21–16:21 CST；Quantum Hood mint 12-10 20:00 CST、Hood Pixel Army free mint 12-10 22:00 CST，均 >2h）。
观察名单重判：@QwaddlePad / @buisb_ai 基础设施，@GoblinVerseNFT / @Holdryn / @premonkeys 官号 0 帖仅 bio，@aevionlabs 工作室，均仍观察。
面板：https://reboot7454.github.io/early-scout/
```

## 下一轮轮换（R2762 偶数）

- ufNext: 2000 @SpeculaAgents
- mentionsNext: ["DogeEVM", "LayerZero", "BTC"]；mentionsNextRest: ["台子/Meme"]
- silentNext: 挖矿（scripts/silent_accounts.py plan --round 2762 → "GPU mine"）

- dsNote: DeepSeek deepseek-flash：筛选思考开启 finish=length、content 为空 → 思考关闭 + json_object 成功（admit 3 / watch 10 / reject 3）；文案与 alert 思考关闭 + json_object 成功。dsFallback=false
- 异常：
 1️⃣ DeepSeek 筛选思考开启 finish=length 空结果，按规则立刻思考关闭 + json_object 重试成功。
 2️⃣ UF 50 号：38 成功 / 12 个 404；必盯 227 号：208 成功 / 19 个 404（只记录未删名单）。
 3️⃣ 候选复核 @gremlinzz_co、@StarkQuanta 404。
 4️⃣ 静号返回用户缺帖数字段 → filter skipped posts_unknown 20。
 5️⃣ @Hashheadss DS 文案 drawbacks 提到「偏基础设施/工具属性」，但官号明确「Whitelist open」「before the mint」，DS 判 admit，按收录建卡。
 6️⃣ discord_pending_candidates.json 为未跟踪文件（脚本输出），未提交。

- pushSha: 16d9821（数据 + docs + follow_graph + RESULT 同一提交）
