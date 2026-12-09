# RESULT R2738

- 时间：2026-12-10 06:06 CST
- 重叠检查：开跑前 git pull 已最新（HEAD=origin/main=434222b = R2737 RESULT），meta.round=2737，无 R2738 提交、无雷达扫描进程（fetch/follow_graph/deepseek/silent_accounts/getxapi）、_r2738_x 不存在 → 无重叠；推送前再 fetch 确认远端无同轮。
- provider: getxapi（开跑 x_budget ROUND_INTERVAL_MIN=10：共享 stored remaining 192 → mode tight / softCap 10 / minSpend 10 / silentCap 1；用付费 GetXAPI 按 ample 力度扫全栏。未调用共享 X 连接器，未申请审批，xBlocked=false。）
- xBlocked: false
- xReads: 296（共享 0 + GetXAPI 主扫 296：UF user/tweets 逐号 50、必盯 user/tweets 逐号 230、六薄栏独立 KW 6、核心栏 KW 5（含打新）、薄栏 mentions 3（DogeEVM / LayerZero / BTC）、其余 mentions 1（GO盘）；静号 1（Starknet user-search "Starknet mint"））。另：kwcore_GO盘 2 次 429 后退避重试成功；复核/抽查 2；关注图谱本轮 70；getxapi me 2。本轮跳过 from: 合并 advanced_search，全程串行，无并发覆盖。
- remainingBefore: 192（共享）；remaining: 192（共享，本轮未用）；mode: tight（共享）→ GetXAPI ample
- softCap 10 / minSpend 10；silentCap 1（付费仍跑）
- GetXAPI: 开跑 balance_total 31.257 → 收盘 30.889；spendUsdEst≈0.368（含关注图谱 70 次、UF 50 号、必盯 230 号逐号读、429 重试）。
- ufCursor: 800 @Variant_nft → 849 @LastCall4vx（50 号，800-849），next=850 @Oddwings_；片内与薄栏必盯重叠：@tapebitprotocol / @Flizyapp（在 UF 分片读，已从必盯去掉，必盯 230 号）
- laneReads: UF user/tweets 50（25 成功 / 25 个 404）；必盯 user/tweets 230（211 成功 / 19 个 404）；六薄栏独立 KW 6 全部跑到（LayerZero / Tape/电路 / GIWA / DogeEVM / BTC / Starknet）；核心栏 5（打新、挖矿、台子/Meme、GO盘、Elysium）；薄栏 mentions DogeEVM / LayerZero / BTC 3；其余 mentions GO盘 1；静号 Starknet user-search 1
- kwDeferred: []

## 新收录

- 0 张。
- DeepSeek 批量筛选（deepseek-flash）：思考开启 finish=length（content 0，推理 6000 tokens 用尽）→ 思考关闭+json_object finish=stop：admit 0，followGraphAdmit 0，silentAdmit 0，le2h []；watch 8：@Ordcraft_World（第三方称 12 月第三周 mint）、@bell247_trade（$BELL launching soon 无钟点）、@euclidagentxyz（Elysium. Soon.）、@vendysolpad / @Hitchpadxyz（Solana 发射台）、@kinetixterminal（交易终端）、@qeepwallet（钱包基础设施）、@numencash（库内）。
- 人工复核：静号 @Starknet_Inu 1 帖 PumpFun/Solana meme → 不收；@DeVinci__Bot 的 $BELL（Elysium 7.5K mcap 新币）与 @bell247_trade 的 Bell 杠杆股票代币不是同一项目，后者无钟点 → watch。

## ≤2h 窗口

- 本轮窗口约 06:02–08:02 CST。
- 无新的官号确认 ≤2h 窗口（DS le2h []；本地窗口关键词扫描亦无官号钟点）。
- 已通知不重复：Glass Launchpad $GLASS 12-10 01:00 CST（R2720）；Wasteland Skulls WL 12-10 02:00 CST / Public 03:00 CST（R2722）。
- @qubytfun perps「next few hours」无确切钟点；@RuninAI_com 每日 20:00 CST PoW 窗口 >2h；@secretwiz_rgb 快照 12-15 1PM UTC >2h。

## silentAccounts

- ran: true（Starknet，scripts/silent_accounts.py plan --round 2738 → userQuery "Starknet mint"）
- GetXAPI user/search 返回 13 个用户（多为社区号/个人号/老铭文）
- seen 13 / sentToReview 1（@Starknet_Inu，复核 PumpFun/Solana meme → 不收）/ admitted 0 / skipped 12（too_many_posts 4、not_new 7、protected 1）

## followGraph

- ran: true（06:01 CST 运行 scripts/follow_graph_scan.py，ok，errors 0，calls 70；跑前备份 follow_graph/ 至 _r2738_x/fg_backup/。开跑时工作区已有一份未提交的 05:48 CST 扫描，另存 _r2738_x/fg_prior_0548/，合并计入）
- smart 新增 12（全为 KOL/交易员个人号 → 不收）；big 新增 47+40（去重 73），多为新注册空号/僵尸号/meme；@vendysolpad / @Hitchpadxyz Solana 发射台、@kinetixterminal 交易终端 → watch；admitted 0

## 软债

- www.canton.network 200；glazecorp.io 429；playground.token.works 200（05:50 CST 探测）→ cantonPadWatch / glazeWatch / tokenWorksPlaygroundWatch lastChecked 2026-12-10 06:06 CST

## 面板

- docsSynced: true（bash scripts/sync_docs_panel.sh，docs round=2738，added=[]）
- meta.round 2738；meta.previousRound 2737；上一轮 newThisRound 已为空；meta.newThisRound=[]；meta.round2738Added=[]；meta.ufCursorR2738 写入（next 850 @Oddwings_）；meta.silentNext=打新；meta.mentionsNext=["Starknet","Tape/电路","GIWA"]；meta.mentionsNextRest=["Elysium"]
- data.json 按原紧凑格式（separators=(',',':')，ensure_ascii=True）写入，写入前备份 _r2738_x/data_pre_apply_r2738.json

## notify

- notify: false（无真新收录、无新的官号确认 ≤2h 窗口）

## 下一轮轮换

- ufNext: 850 @Oddwings_
- mentionsNext: ["Starknet","Tape/电路","GIWA"]；mentionsNextRest: ["Elysium"]
- silentNext: 打新（"fair mint"）

- dsNote: 批量筛选 DeepSeek deepseek-flash：思考开启 finish=length（content 0）→ 思考关闭+json_object finish=stop：admit 0，watch 8，le2h []，followGraphAdmit []，silentAdmit []。dsFallback=false
- discordPeekDeferred: false（只作对照，本轮未读）
- 异常：① 按前轮教训，UF 分片和必盯直接 user/tweets 逐号读，跳过 from: 合并 advanced_search；全部 fetch 串行。② UF 50 号：25 成功 / 25 个 404（R2737 为 15 个 404；抽查 @Variant_nft user/info 亦 404，只记录未删名单）；必盯 230 号：211 成功 / 19 个 404。③ kwcore_GO盘 2 次 429，退避后重试成功。④ 关注图谱工作区开跑时已有未提交 05:48 CST 扫描，本轮 06:01 CST 再跑，合并两次相对 R2737 05:32 底稿的新增。⑤ DS 思考开启 finish=length → 思考关闭 + json_object 重试成功。⑥ 无 lane deferred。
- pushSha: （见下方提交后补记）
