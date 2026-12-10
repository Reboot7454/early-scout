# RESULT R2762

- 时间：2026-12-10 15:18 CST
- 重叠检查：开跑 15:05 CST git pull：Already up to date（远端 main = 7ba1d4d）；无 _r2762* 目录、无其他轮次雷达流水线进程；data.json meta.round=2761 → 无重叠，开跑 R2762。UF 只启动 1 个 uf_tweets 进程。
- provider: getxapi（开跑 x_budget：共享 stored remaining 192 → mode tight / softCap 10 / minSpend 10 / silentCap 1；用付费 GetXAPI 按 ample 力度扫全栏。未调用共享 X 连接器，未申请审批，xBlocked=false。）
- xBlocked: false
- xReads: 292（共享 0 + GetXAPI 主扫 292：UF user/tweets 逐号 50、必盯 user/tweets 逐号 226、六薄栏独立 KW 6、核心栏 KW 5、薄栏 mentions 3（DogeEVM / LayerZero / BTC）、其余 mentions 1（台子/Meme）、静号 1（挖矿 user-search "GPU mine"））。另：关注图谱 70（本轮 15:06 CST 实跑）；候选复核 user/tweets 22 + user/info 22；账户查询 2。
- remainingBefore: 192（共享）；remaining: 192（共享，本轮未用）；mode: tight（共享）→ GetXAPI ample
- softCap 10 / minSpend 10；silentCap 1
- GetXAPI: 开跑 balance_total 22.027 → 收盘 21.62；本轮 spendUsdEst≈0.407（含关注图谱与候选复核）。
- ufCursor: 2000 @SpeculaAgents → 2049 @MelloraLP（50 号），next=2050 @EmberfallGiwa；片内与薄栏必盯重叠 6 号（layermachines / 00000dotfun / ZeroFrens / zropunks / LayerRun / FARMER_Bet），只在 UF 读一次 → 必盯 226 号
- laneReads: UF user/tweets 50（39 成功 / 11 个 404）；必盯 user/tweets 226（18 段；208 成功 / 18 个 404）；六薄栏独立 KW 6 全部跑到（LayerZero / Tape/电路 / GIWA / DogeEVM / BTC / Starknet）；核心栏 5（打新、挖矿、台子/Meme、GO盘、Elysium）；薄栏 mentions DogeEVM / LayerZero / BTC 3；其余 mentions 台子/Meme 1；静号 挖矿 user-search 1
- kwDeferred: []
- admissionRuleApplied: true（实际发送的筛选提示 _r2762_x/ds_prompt.json 经 python3 scripts/ensure_admission_rule.py 打印 admissionRuleApplied=true，「规则：」最前面为 ADMISSION_RULE.md 原文，含「没有具体 mint/预售钟点，不能因此不收录」；文案提示 _r2762_x/ds_copy_prompt.json 同样 admissionRuleApplied=true）
- enforceAdmissionAfterDs: true（DeepSeek 返回之后、写 data.json 之前运行 python3 scripts/enforce_admission_after_ds.py --decisions _r2762_x/ds_out_off.txt --evidence _r2762_x/review_info.json --evidence _r2762_x/review_tweets.json --library data.json --report _r2762_x/enforce_admission.json → candidates=17 overrides=1 overrideHandles=["@quantumratsnft"]）

## 新收录（6 张，全部 打新，focus:false，links.x 已填）

- GoblinVerse（goblinverse-nft，打新，@GoblinVerseNFT，Ethereum）：官号 0 帖；bio「Bringing the stock market into NFTs through ERC-6551 Coming soon on @ethereum ⚒️」。R2761 观察名单 → 按 14:40 修复（bio 预告=官号自述）升级；DS admit
- Holdryn（holdryn，打新，@Holdryn，Robinhood Chain）：官号 0 帖；bio「3500 free mint Holdryns connected to real world launching soon on @RobinhoodApp」。R2761 观察名单 → 升级；DS admit
- Premonkeys（premonkeys，打新，@premonkeys，Ethereum）：官号 0 帖；bio「▣ Collectively unusual. Individually unforgettable. ▣ 9,999 pixel monkeys on Ethereum. ▣ Opening soon.」。R2761 观察名单 → 升级；DS admit
- Mutro（mutro-nfts，打新，@Mutro_nfts，Robinhood Chain）：官号 0 帖；bio「3333 freemints Mutros finding their way to @RobinhoodApp」。R2761 观察名单（Discord gap_15）→ 升级；DS admit
- Qrystal | Quantum-Safe RGB（qrystal-rgb，打新，@QrystalRGB，Bitcoin RGB）：官号原创帖 12-09 23:51 CST「Qrystal mint opens tomorrow — Dec 10, 19:00 (UTC+8) / 11:00 UTC. Whitelist: 420 addresses, 5 free each. Public: up to 10 per address. Mint: https://qrystal.fun/mint」；12-10 15:11 CST「Mint opens in under 4 hours, Dec 10 19:00 UTC+8」。来源：前轮 R2695 静号观察（无钟点）→ 本轮官号确认开铸时间，升级；DS admit
- Quantum Rats（quantum-rats-nft，打新，@quantumratsnft，链未公布）：官号原创帖 12-10 14:13 CST「Been working on something Quantum Rats 🐀 … 2,000 pixel rats … Early supporters will have advantages … More soon」；bio「2000 Pixel Rats Collection Coming On ?」。DS watch → 机械复核 OVERRIDE watch -> admit，按收录建卡
- 6 个官号均已追加进 meta.userFollowWatch.accounts 末尾（UF 游标不受影响）。

## 观察名单重判（R2761 观察名单 10 个，本轮全部重新拉取官号 user/info + user/tweets）

- @GoblinVerseNFT → 收录（仍 0 帖，bio「Coming soon on Ethereum」）
- @Holdryn → 收录（仍 0 帖，bio「3500 free mint … launching soon」）
- @premonkeys → 收录（仍 0 帖，bio「Opening soon」）
- @Mutro_nfts → 收录（仍 0 帖，bio「3333 freemints …」）
- @quantumratsnft → 收录（机械复核覆盖；官号原创帖含「More soon」）
- @QwaddlePad → watch（NFT launchpad/marketplace 基础设施）
- @buisb_ai → watch（CAS20 发射台基础设施）
- @aevionlabs → watch（研发工作室）
- @gremlinzz_co → watch（GetXAPI 仍 404，无法核实官号）
- @StarkQuanta → watch（GetXAPI 仍 404，无法核实官号）
- 另：@QrystalRGB（R2695–R2697 因无钟点观察）→ 本轮官号确认 19:00 CST 开铸 → 收录

## 其他候选

- watch：@nooddies_hood（官号 0 帖，仅第三方 OwlLfg 列表）、@AbraxusAvatars（Discord gap_8；Zealy 活动，无 mint 预告）、@LeanLaunchSol（关注图谱 big；Solana launchpad）、@porter_pad（关注图谱 big；0 帖，基础设施）
- reject：@KenomicAI（AI 发币平台；第三方称 Keniverse free mint，官号未确认）、@BlockFarmGame（游戏，pre-sale 已开始）

## ≤2h 窗口

- 本轮窗口 15:05–17:05 CST。
- 无新的官号确认 ≤2h 窗口（DS le2h []）。@QrystalRGB 官号确认 12-10 19:00 CST 开铸，>2h。Quantum Hood 20:00 CST、Hood Pixel Army 22:00 CST 均 >2h。

## silentAccounts

- ran: true（挖矿，scripts/silent_accounts.py plan --round 2762 → userQuery "GPU mine"）
- GetXAPI user/search 返回 20 个用户
- seen 20 / sentToReview 0 / admitted 0 / skipped 20（posts_unknown 19、already_in_library 1）

## followGraph

- ran: true（本轮 15:06 CST 实际运行 python3 scripts/follow_graph_scan.py；对比底稿 _r2762_x/fg_baseline_snapshot_r2761close.json = R2761 收盘快照）
- newSmartFollows 6 / newBigFollowers 99
- 项目样候选核实：@porter_pad、@LeanLaunchSol → 台子/基础设施 watch；admitted 0

## Discord 补漏

- discordRawDiff：已运行 python3 scripts/discord_raw_diff.py（开跑 pendingNotInLibrary=2310；收录后复跑 2306）
- 本轮从 Discord 库外候选收录 1 张：mutro-nfts（Discord gap_15，同时是 R2761 观察名单，按 bio-only 修复升级）
- raw/ 24 个文件 mtime 全为 12-10 12:40 CST → 无更新抓取 → discordPeekDeferred=true

## 软债

- www.canton.network 200；glazecorp.io 429；playground.token.works 200（15:06 CST 探测）→ cantonPadWatch / glazeWatch / tokenWorksPlaygroundWatch lastChecked 2026-12-10 15:17 CST

## 面板

- docsSynced: true（bash scripts/sync_docs_panel.sh，docs round=2762，added=6）
- meta.round 2762；meta.previousRound 2761；meta.newThisRound=[goblinverse-nft, holdryn, premonkeys, mutro-nfts, qrystal-rgb, quantum-rats-nft]；meta.round2762Added 同；R2761 的 3 张卡 newThisRound=false
- meta.ufCursorR2762 写入（next 2050 @EmberfallGiwa）；meta.silentNext=台子/Meme；meta.mentionsNext=["Starknet","Tape/电路","GIWA"]；meta.mentionsNextRest=["GO盘"]
- 写入前备份 _r2762_x/data_pre_apply_r2762.json；库内 hood-roost 卡未动

## notify

- notify: true（6 张真新收录）
- alertMessage:
```
【早期打新雷达 R2762】
本轮新收录 6 个：@GoblinVerseNFT / @Holdryn / @premonkeys / @Mutro_nfts 为 R2761 观察名单，按 14:40 修复（官号 0 帖仅 bio 预告=官号自述）升级收录；@QrystalRGB 为前轮（R2695）因无钟点观察，本轮官号确认 12-10 19:00 CST 开铸、WL 420 地址×5 免费，升级收录；@quantumratsnft 为机械复核覆盖收录。
本轮无新的官号确认 ≤2h 开盘窗口（本轮窗口 15:16–17:16 CST；Qrystal 19:00 CST、Quantum Hood 20:00 CST、Hood Pixel Army 22:00 CST，均 >2h）。
观察名单重判：@QwaddlePad / @buisb_ai 基础设施，@aevionlabs 工作室，@gremlinzz_co / @StarkQuanta 404 无法核实，仍观察。
面板：https://reboot7454.github.io/early-scout/
```

## 下一轮轮换（R2763）

- ufNext: 2050 @EmberfallGiwa
- mentionsNext: ["Starknet", "Tape/电路", "GIWA"]；mentionsNextRest: ["GO盘"]
- silentNext: 台子/Meme（scripts/silent_accounts.py plan --round 2763 → "launchpad"）

- dsNote: DeepSeek deepseek-flash：筛选思考开启 finish=length、content 为空 → 思考关闭 + json_object 成功（admit 5 / watch 10 / reject 2）；文案与 alert 思考关闭 + json_object 成功。dsFallback=false
- 异常：
 1. DeepSeek 筛选思考开启 finish=length 空结果，按规则立刻思考关闭 + json_object 重试成功。
 2. UF 50 号：39 成功 / 11 个 404；必盯 226 号：208 成功 / 18 个 404（只记录未删名单）。
 3. kwcore_Elysium 首次超时，退避 5s 后成功。
 4. 候选复核 @gremlinzz_co、@StarkQuanta 仍 404。
 5. 机械复核覆盖 @quantumratsnft 依据是官号原创帖末尾「More soon」（叙事帖），按脚本结果落库，供用户复核。

- pushSha: 4cfa7ba（数据 + docs + follow_graph + RESULT 同一提交）
