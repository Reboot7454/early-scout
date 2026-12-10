# RESULT R2760

- 时间：2026-12-10 14:00 CST
- 重叠检查：开跑 13:47 CST git pull：Already up to date（远端 main = 9f85230）；无 _r2760* 雷达流水线进程、无其他轮次在写库 → 无重叠，开跑 R2760。收盘前再查远端仍 9f85230。
- provider: getxapi（开跑 x_budget：共享 stored remaining 192 → mode tight / softCap 10 / minSpend 10 / silentCap 1；用付费 GetXAPI 按 ample 力度扫全栏。未调用共享 X 连接器，未申请审批，xBlocked=false。）
- xBlocked: false
- xReads: 293（共享 0 + GetXAPI 主扫 293：UF user/tweets 逐号 50、必盯 user/tweets 逐号 227、六薄栏独立 KW 6、核心栏 KW 5、薄栏 mentions 3（DogeEVM / LayerZero / BTC）、其余 mentions 1（打新）、静号 1（Starknet user-search "Starknet mint"））。另：关注图谱 70（13:46 CST 误调用扫描，计入本轮关注图谱结果）；候选复核 user/tweets 22 + user/info 19；账户查询 1。
- remainingBefore: 192（共享）；remaining: 192（共享，本轮未用）；mode: tight（共享）→ GetXAPI ample
- softCap 10 / minSpend 10；silentCap 1（付费仍跑）
- GetXAPI: 开跑 balance_total 22.763（R2759 收盘 22.839 → 13:46 关注图谱扫描后 22.763）→ 收盘 22.422；本轮 spendUsdEst≈0.341（不含 13:46 关注图谱约 0.076）。
- ufCursor: 1900 @KToonsNFT → 1949 @DeadZonecrypto（50 号），next=1950 @zolkdotio；片内与薄栏必盯重叠 5 号（LingxiPet / LaunchOnPangea / DoyakFun / ITSMEkkdot / ARIWA_on_Giwa），只在 UF 读一次 → 必盯 227 号
- laneReads: UF user/tweets 50（38 成功 / 12 个 404）；必盯 user/tweets 227（18 段；207 成功 / 20 个 404）；六薄栏独立 KW 6 全部跑到（LayerZero / Tape/电路 / GIWA / DogeEVM / BTC / Starknet）；核心栏 5（打新、挖矿、台子/Meme、GO盘、Elysium，含打新 kwCore）；薄栏 mentions DogeEVM / LayerZero / BTC 3；其余 mentions 打新 1；静号 Starknet user-search 1
- kwDeferred: []
- admissionRuleApplied: true（实际发送的筛选提示 _r2760_x/ds_prompt.json 经 python3 scripts/ensure_admission_rule.py 打印 admissionRuleApplied=true，提示「规则：」最前面为 ADMISSION_RULE.md 原文，含「没有具体 mint/预售钟点，不能因此不收录」；文案提示 _r2760_x/ds_copy_prompt.json 同样 admissionRuleApplied=true）
- enforceAdmissionAfterDs: true（DeepSeek 返回之后、写 data.json 之前运行 python3 scripts/enforce_admission_after_ds.py --decisions _r2760_x/ds_out_off.txt --evidence _r2760_x/review_info.json --evidence _r2760_x/review_tweets.json --evidence _r2759_x/review_info.json --evidence _r2759_x/review_tweets.json --library data.json --report _r2760_x/enforce_admission.json → candidates=19 overrides=1 overrideHandles=['@h00dr00st']）

## 新收录（7 张，全部 打新，focus:false，links.x 已填）

- Moripals Hood（moripals-hood，打新，@moripalshood，Robinhood Chain / OpenSea）：官号原创帖 12-07 11:46 CST「3,333 Moripals on Robinhood Chain. GTD free, FCFS 0.000165 ETH, public 0.00066 ETH. … Drop soon on OpenSea.」；来源 Discord gap_9
- Quantum Hood（quantum-hood，打新，@Quantum_hood，Robinhood Chain）：官号原创帖 12-09 16:30 CST「QUANTUM HOOD MINT TOMORROW! … Time: 12:00 UTC … $QHOOD … Mint fee: 0.0004 ETH」→ mint 12-10 20:00 CST；来源 Discord gap_8
- TENZI（tenzi，打新，@TenziToken，BNB Chain）：官号原创帖 12-06 04:24 CST「… Now, we're almost ready to open the doors.」；bio「5,000 Genesis Spots」；来源 Discord gap_15
- Mintsuki（mintsuki，打新，@Mintsukioo，Robinhood Chain）：官号「Mintsuki is coming」「the Mintsuki Waifu Society is open」；来源 观察名单重判（R2759 watch）
- Moomis（moomis，打新，@RobinMoomis，Robinhood Chain）：官号 12-09 01:41 CST「The club is open. get in now ↓ https://Moomis.xyz」；来源 观察名单重判（R2759 watch），Discord alpha-1
- Wizdom.AI（wizdom-ai，打新，@WizdomNFT_RH，Robinhood Chain）：官号 12-06 23:25 CST「Get your own AI agent … Apply here: https://www.wizdomnft.xyz/#mint」；bio「Coming soon on @Robinhoodcrypto」；来源 观察名单重判（R2759 watch），Discord alpha-1-backup
- H00d R00st / Roost Punks（hood-roost，打新，@H00dR00st，Robinhood Chain）：官号原创帖 12-04 01:45 CST「Roost Punks GTD application is Open 1111 FREE MINT on Robinhood」；来源 机械复核覆盖（enforce_admission_after_ds OVERRIDE watch→admit）；DS 本轮以「GTD 申请与快照 12-06 已过」判 watch
- 7 个官号均已追加进 meta.userFollowWatch.accounts 末尾（UF 游标不受影响）。

## watch / reject（观察名单按新门槛重新判断）

- watch：@QwaddlePad（NFT launchpad/marketplace 基础设施）、@H00dR00st → 被机械复核覆盖为收录、@buisb_ai（CAS20 发射台）、@GoblinVerseNFT（官号 0 帖，仅 bio「Coming soon on Ethereum」）、@Holdryn（官号 0 帖，仅 bio「3500 free mint … launching soon」）、@aevionlabs（关注图谱 big 新增；工作室「Project 001 — Coming soon」，无具体项目）
- reject：@basemintlaunch（关注图谱 smart 新增；bio「Live on Base」，launchpad 已上线，2023 年号）、@usepropium（关注图谱 smart 新增；官号 12-10 02:08 CST「PropiumVault is live on Elysium」，$PROP 12-03 已上线）、@cantileverliq（关注图谱 smart 新增；$CLIQ 已发币并持续 buy and burn）、@Proofmintio（关注图谱 big 新增；官号 12-10 12:03 CST「$PROOF mining is live on BNB Chain」，交易 12-16 开）、@KenomicAI（第三方提及 Keniverse free mint，官号未发；成熟 testnet 平台）、@AnthroAnts（$ANTS 已发币 meme）
- @premonkeys：DeepSeek 本轮 admit，但 R2759 后补漏已明确记入 meta.postR2759DiscordAdds.notAdmitted「bio-only，0 帖，弱」→ 本轮不建卡（沿用该决定），RESULT 标注供用户复核。

## ≤2h 窗口

- 本轮窗口 13:47–15:47 CST。
- 无新的官号确认 ≤2h 窗口（DS le2h []）。Quantum Hood 官号确认 mint 12-10 12:00 UTC = 20:00 CST（>2h）。

## silentAccounts

- ran: true（Starknet，scripts/silent_accounts.py plan --round 2760 → userQuery "Starknet mint"）
- GetXAPI user/search 返回 13 个用户；userName 已规范化为 username
- seen 13 / sentToReview 0 / admitted 0 / skipped 13（posts_unknown 12、protected 1；社区号/个人号/无关号）

## followGraph

- ran: true（沿用 13:46 CST 那次扫描，未再运行 follow_graph_scan.py；对比底稿 _r2760_x/fg_baseline_snapshot_r2759close.json = R2759 收盘快照 12:52 CST）
- last_result 计数 smart 16 / big 129（newSmartNotInLibrary 15 / newBigNotInLibrary 129）；去重后 big 116 个 handle；与底稿快照集合差一致（smart 16 / big 116）
- 项目样候选核实：@basemintlaunch、@usepropium、@cantileverliq、@Proofmintio、@aevionlabs → admitted 0（见 watch/reject）

## Discord 补漏

- discordRawDiff：已运行 python3 scripts/discord_raw_diff.py（开跑 pendingNotInLibrary=2316；收录后复跑 pending=2310）
- 优先筛 alpha-1 / alpha-1-backup / smart-accounts-tracker；gap_* 与 a3_* 按关键词抽查
- 本轮从 Discord 已抓取内容收录 6 张：moripals-hood（gap_9）、quantum-hood（gap_8）、tenzi（gap_15）、mintsuki（gap_4，观察升级）、moomis（alpha-1，观察升级）、wizdom-ai（alpha-1-backup，观察升级）
- raw/ 最新消息：a3_1 2026-12-10T04:26Z（12:26 CST）、smart-accounts-tracker 04:21Z（12:21 CST）、alpha-1 03:00Z（11:00 CST），文件 mtime 12:40 CST → 无更新抓取 → discordPeekDeferred=true

## 软债

- www.canton.network 200；glazecorp.io 429；playground.token.works 200（13:50 CST 探测）→ cantonPadWatch / glazeWatch / tokenWorksPlaygroundWatch lastChecked 2026-12-10 13:59 CST

## 面板

- docsSynced: true（bash scripts/sync_docs_panel.sh，docs round=2760，added=7）
- meta.round 2760；meta.previousRound 2759；meta.newThisRound=[moripals-hood, quantum-hood, tenzi, mintsuki, moomis, wizdom-ai, hood-roost]；meta.round2760Added 同；R2759 的 5 张卡 newThisRound=false
- meta.ufCursorR2760 写入（next 1950 @zolkdotio）；meta.silentNext=打新；meta.mentionsNext=["Starknet","Tape/电路","GIWA"]；meta.mentionsNextRest=["挖矿"]
- 写入前备份 _r2760_x/data_pre_apply_r2760.json

## notify

- notify: true（7 张真新收录）
- alertMessage:
```
【早期打新雷达 R2760】
本轮新收录 7 个：Moripals Hood（打新/Robinhood Chain·OpenSea，官号公布 GTD 免费、FCFS 0.000165 ETH，Drop soon）、Quantum Hood（打新/Robinhood 量子铭文，官号确认 mint 12-10 20:00 CST）、TENZI（打新/BNB Chain，官号「almost ready to open the doors」，5,000 Genesis Spots）、Mintsuki（打新/Robinhood，官号「is coming」「Waifu Society is open」，观察升级）、Moomis（打新/Robinhood，官号「The club is open」，观察升级）、Wizdom.AI（打新/Robinhood，官号申请入口 + Coming soon，观察升级）、H00d R00st / Roost Punks（打新/Robinhood，官号 1,111 免费 mint + GTD 申请，机械复核覆盖 watch→admit）。
本轮无新的官号确认 ≤2h 开盘窗口（Quantum Hood 20:00 CST，>2h）。
面板：https://reboot7454.github.io/early-scout/
```

## 下一轮轮换（R2761 奇数）

- ufNext: 1950 @zolkdotio
- mentionsNext: ["Starknet", "Tape/电路", "GIWA"]；mentionsNextRest: ["挖矿"]
- silentNext: 打新（scripts/silent_accounts.py plan --round 2761 → "fair mint"）

- dsNote: DeepSeek deepseek-flash：筛选思考开启 finish=length、content 为空 → 思考关闭 + json_object 成功（admit 7 / watch 6 / reject 6）；文案与 alert 思考关闭 + json_object 成功。dsFallback=false
- 异常：
 1️⃣ 关注图谱 13:46 CST 已被误调用扫描一次，本轮未再运行 follow_graph_scan.py，直接用该次结果。
 2️⃣ UF 开跑时误启动了第二个 uf_tweets 进程，约 20 秒内发现并结束，未造成重复计数（输出按 handle 去重）。
 3️⃣ UF 50 号：38 成功 / 12 个 404；必盯 227 号：207 成功 / 20 个 404（只记录未删名单）。
 4️⃣ 静号 Starknet 返回用户多缺帖数字段 → filter skipped posts_unknown 12。
 5️⃣ 机械复核覆盖 @H00dR00st（DS watch：GTD 申请/快照 12-06 已过）→ 按脚本收录；该项目是否仍可参与请用户复核。
 6️⃣ DeepSeek 本轮 admit @premonkeys，但 R2759 后补漏已记 notAdmitted（bio-only 0 帖）→ 本轮未建卡。
 7️⃣ discord_pending_candidates.json 为未跟踪文件（脚本输出），未提交。

- pushSha: 148c25f（数据 + docs + follow_graph + RESULT 同一提交）
