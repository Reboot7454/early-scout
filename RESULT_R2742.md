# RESULT R2742

- 时间：2026-12-10 07:20 CST
- 重叠检查：开跑前 git pull 已最新（HEAD=origin/main=13619d1 = R2741 RESULT），meta.round=2741，无 R2742 提交、无雷达扫描进程（仅有一个外部 follow_graph_scan --help 进程在跑关注图谱）；推送前再 fetch 确认远端无同轮 → 无重叠。
- provider: getxapi（开跑 x_budget ROUND_INTERVAL_MIN=10：共享 stored remaining 192 → mode tight / softCap 18 / minSpend 14 / silentCap 1；用付费 GetXAPI 按 ample 力度扫全栏。未调用共享 X 连接器，未申请审批，xBlocked=false。）
- xBlocked: false
- xReads: 294（共享 0 + GetXAPI 主扫 293：UF user/tweets 逐号 50、必盯 user/tweets 逐号 228、六薄栏独立 KW 6、核心栏 KW 5、薄栏 mentions 3（DogeEVM / LayerZero / BTC）、其余 mentions 1（台子/Meme）；静号 1（GO盘 user-search "GO launch"））。另：本轮关注图谱 70；getxapi me。
- remainingBefore: 192（共享）；remaining: 192（共享，本轮未用）；mode: tight（共享）→ GetXAPI ample
- softCap 18 / minSpend 14；silentCap 1（付费仍跑）
- GetXAPI: 开跑 balance_total 29.759（R2741 收盘）→ 收盘 29.395；spendUsdEst≈0.364（含本轮关注图谱 70 次）。
- ufCursor: 1000 @Play_Quan → 1049 @o1_exchange（50 号，1000-1049），next=1050 @Jellysiumpad；片内与薄栏必盯重叠：@gasokfun / @void_dex / @TapePetDao / @0rigindotfun（在 UF 分片读，已从必盯去掉，必盯 228 号）
- laneReads: UF user/tweets 50（32 成功 / 18 个 404）；必盯 user/tweets 228（209 成功 / 19 个 404）；六薄栏独立 KW 6 全部跑到（LayerZero / Tape/电路 / GIWA / DogeEVM / BTC / Starknet）；核心栏 5（打新、挖矿、台子/Meme、GO盘、Elysium）；薄栏 mentions DogeEVM / LayerZero / BTC 3；其余 mentions 台子/Meme 1；静号 GO盘 user-search 1
- kwDeferred: []

## 新收录

- 0 张。
- 批量筛选 DeepSeek deepseek-flash：思考开启 finish=length（content 0，推理 6000 tokens 用尽）→ 思考关闭+json_object finish=stop：admit 0，watch 14，le2h []，followGraphAdmit []，silentAdmit []。
- 人工复核：关注图谱 smart @Gpufy_RH（RH 可验证 GPU 算力，bio 带合约 0x1199…）→ watch；big 多空号/个人/KOL，@BananaSwap_io 基础设施、@QortexAI memecoin → 不收；@LatchedPad 库内；静号 GO launch 20 用户全 skipped；第三方早期项目列表点名号无官号钟点 → 维持 watch。

## ≤2h 窗口

- 本轮窗口 07:08–09:08 CST。
- 无新的官号确认 ≤2h 窗口（DS le2h []；本地窗口关键词扫描亦无官号钟点）。
- 已通知不重复：Quantum Koala WL/Public、The Eyes WL/Public、RATS CheesePad、HOODKIN、Chainbitz、KitzyClubz、DRACHENFLUG、Hoodwale、NEV4、Glass Launchpad $GLASS 12-10 01:00 CST（R2720）；Wasteland Skulls WL 12-10 02:00 / Public 03:00 CST（R2722）。已知 >2h：Hood Pixel Army free mint 12-10 22:00 CST、Fido's Friends Club 12-11。

## silentAccounts

- ran: true（GO盘，scripts/silent_accounts.py plan --round 2742 → userQuery "GO launch"）
- GetXAPI user/search 返回 20 个用户
- seen 20 / sentToReview 0 / admitted 0 / skipped 20（too_many_posts 19 / not_new 1）

## followGraph

- ran: true（07:09 CST 实际运行 scripts/follow_graph_scan.py，ok，errors 0，calls 70；对比 R2741 06:50 CST 底稿）
- smart 新增 1（@Gpufy_RH → watch）；big 新增 42（去重 37）→ 不收；admitted 0

## 软债

- www.canton.network 200；glazecorp.io 429；playground.token.works 200（07:12 CST 探测）→ cantonPadWatch / glazeWatch / tokenWorksPlaygroundWatch lastChecked 2026-12-10 07:19 CST

## 面板

- docsSynced: true（bash scripts/sync_docs_panel.sh，docs round=2742，added=[]）
- meta.round 2742；meta.previousRound 2741；meta.newThisRound=[]；meta.round2742Added=[]；meta.ufCursorR2742 写入（next 1050 @Jellysiumpad）；meta.silentNext=LayerZero；meta.mentionsNext=["Starknet","Tape/电路","GIWA"]；meta.mentionsNextRest=["GO盘"]
- data.json 按原紧凑格式（separators=(',',':')，ensure_ascii=True）写入，写入前备份 _r2742_x/data_pre_apply_r2742.json

## notify

- notify: false（无真新收录、无新的官号确认 ≤2h 窗口）

## 下一轮轮换

- ufNext: 1050 @Jellysiumpad
- mentionsNext: ["Starknet","Tape/电路","GIWA"]；mentionsNextRest: ["GO盘"]
- silentNext: LayerZero（"LayerZero OFT"）
- 依据：薄栏 mentions 两组交替：偶数轮 DogeEVM/LayerZero/BTC，奇数轮 Starknet/Tape/电路/GIWA → R2743 奇数 → Starknet/Tape/电路/GIWA。其余 mentions 5 轮循环 打新→挖矿→台子/Meme→GO盘→Elysium（R2742 台子/Meme）→ R2743 GO盘。静号 11 栏循环 打新→挖矿→台子/Meme→GO盘→LayerZero→Elysium→Tape/电路→GIWA→DogeEVM→BTC→Starknet（R2742 GO盘）→ R2743 LayerZero（scripts/silent_accounts.py plan --round 2743 亦为 LayerZero "LayerZero OFT"）。

- dsNote: 批量筛选 DeepSeek deepseek-flash：思考开启 finish=length（content 0，推理 6000 tokens 用尽）→ 思考关闭+json_object finish=stop：admit 0，watch 14，le2h []，followGraphAdmit []，silentAdmit []。 dsFallback=false
- discordPeekDeferred: false（只作对照，本轮未读）
- 异常：1️⃣ 按 R2734–R2741 做法，UF 分片和必盯直接 user/tweets 逐号读，跳过 from: 合并 advanced_search；UF、必盯（4 个并行分段 worker，07:17 CST 228/228 完成）、KW/mentions、静号并行但写不同文件。 2️⃣ UF 50 号：32 成功 / 18 个 404；必盯 228 号：209 成功 / 19 个 404（只记录未删名单）。 3️⃣ 关注图谱：本 executor 开跑前（07:09:50 CST）已有一个外部 `python3 scripts/follow_graph_scan.py --help` 进程在跑（脚本不识别 --help，照常扫描），07:11 CST 完成并写入 follow_graph/last_result.json + snapshot.json（07:09 CST，ok，errors 0，calls 70）；期间一次 --help 探测因锁被占 skipped，曾短暂把 last_result 写成 skipped 错误，随后被该扫描结果覆盖。R2741 06:50 CST 底稿完好保存在 _r2741_x/fg_0650/，已备份到 _r2742_x/fg_baseline/；本轮沿用 07:09 CST 这次扫描结果（副本 _r2742_x/fg_0709/），未重复运行以免丢失增量。 4️⃣ 静号 GetXAPI user/search 用户对象只有 userName，按 R2741 方式先补 username/screen_name/public_metrics 再 filter，seen 20。 5️⃣ KW/mentions 15 次全部一次成功，无 429/503；无 lane deferred。 6️⃣ DS 思考开启 finish=length（content 0，推理 6000 tokens 用尽）→ 思考关闭 + json_object 重试成功。
- pushSha: （见下方提交后补记）
