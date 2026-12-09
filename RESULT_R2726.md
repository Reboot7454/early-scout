# RESULT R2726

- 时间：2026-12-10 01:46 CST
- 重叠检查：开跑前 git pull 已最新（HEAD=origin/main=2e087f8 = R2725 RESULT），meta.round=2725，无 _r2726_x、无 R2726 提交、无雷达扫描进程 → 无重叠；推送前再 fetch 确认远端无同轮。
- provider: getxapi（开跑 x_budget：共享 stored remaining 192 → mode tight / softCap 10 / minSpend 10 / silentCap 1；按 2026-12-08 22:22 授权用付费 GetXAPI 按 ample 力度扫全栏。未调用共享 X 连接器，未申请审批，xBlocked=false。）
- xBlocked: false
- xReads: 38（共享 0 + GetXAPI 主扫 37：UF 4（uf0a/uf0b/uf1a/uf1b）、必盯 18（must0a..must8b；片内 6 个薄栏必盯重叠号只在 UF 读一次，must 226 = 232-6）、六薄栏独立 KW 6、核心栏 KW 5（含打新）、薄栏 mentions 3（DogeEVM / LayerZero / BTC）、其余 mentions 1（挖矿）；静号 1（BTC user-search "Ordinals mint"））。另：UF user/tweets 逐号补读 50 号（38 成功 + 12 个 404）、must4b user/tweets 补读 13 号（12 成功 + 1 个 404 @tapefinancerwa）、候选复核 user/tweets 2（@fornacia / @UseOddsFi）、关注图谱 70、getxapi me 2。
- remainingBefore: 192（共享）；remaining: 192（共享，本轮未用）；mode: tight（共享）→ GetXAPI ample
- softCap 10 / minSpend 10；silentCap 1（付费仍跑）
- GetXAPI: 开跑 balance_total 35.07 → 收盘 34.896；spendUsdEst≈0.174（含关注图谱 70 次）。
- ufCursor: 200 @Wheelpadfun → 249 @GiwaGasok（50 号，200-249），next=250 @GIWAForge
- laneReads: UF 4（+ user/tweets 补读）；必盯 18（+ must4b user/tweets 补读）；六薄栏独立 KW 6 全部跑到（LayerZero / Tape/电路 / GIWA / DogeEVM / BTC / Starknet）；核心栏 5（打新、挖矿、台子/Meme、GO盘、Elysium）；薄栏 mentions DogeEVM / LayerZero / BTC 3；其余 mentions 挖矿 1；静号 BTC user-search 1
- kwDeferred: []

## 新收录

- 0 张。
- DeepSeek 批量筛选 admit：@fornacia（关注图谱聪明号新关注，Elysium GPU 算力；官号 12-09 23:28 CST「$FORN is now live on Montra. CA: 0xd50e…」已发币上线）→ 不收；@UseOddsFi（Solana bonding curve 毕业 YES/NO 对赌工具，基础设施，0 帖）→ 不收。
- watch：@venturevbit（关注图谱，2026-12-10 01:23 CST 新号，bio 仅 $Vbit/TG → watch）、@madang_fun（库内，官号预告明日有动作，无钟点）、@glitchesst（MEDIEVAL ORDER，第三方称 mint 12-12 11AM EST = 12-13 00:00 CST）。

## ≤2h 窗口

- 本轮窗口约 01:46–03:46 CST。
- 无新的官号确认 ≤2h 窗口（DS 复核 le2hNew []）。
- 已通知不重复：Wasteland Skulls WL 12-10 02:00 CST / Public 03:00 CST（R2722）。
- The Manings 03:00 CST、Weens on Robinhood ≈03:45 CST：仅第三方日历，无官号确认 → 不通知。
- Hood Pixel Army mint 12-10 22:00 CST（R2725 新卡）：≤2h 外。
- Madang（@madang_fun，库内）官号 12-09 23:23 CST「prepping something nice for you guys tmr」：无钟点，不算窗口。

## silentAccounts

- ran: true（BTC，scripts/silent_accounts.py plan --round 2726 → userQuery "Ordinals mint"）
- GetXAPI user/search 返回 20 个用户（多为 2023 年 Ordinals 老铭文/仿盘；has_more=true，按规则不翻页）
- seen 20 / sentToReview 0 / admitted 0 / skipped 20（posts_unknown 20）

## followGraph

- ran: true（本轮 01:38 CST 运行 scripts/follow_graph_scan.py，ok，errors 0，calls 70；跑前 01:37:30 备份 _r2726_x/fg_backup/）
- 与底稿（R2725 01:18 CST）比对：smart 新增 3（@fornacia 已发币、@akashalight80 个人号、@LiteLLM 基础设施）；big 新增 79（去重 68）
- newSmartFollows: 3；newBigFollowers: 79（去重 68）；admitted: 0

## 软债

- www.canton.network 200；glazecorp.io 429；playground.token.works 200（01:41 CST 探测）→ cantonPadWatch / glazeWatch / tokenWorksPlaygroundWatch lastChecked 2026-12-10 01:46 CST

## 面板

- docsSynced: true（bash scripts/sync_docs_panel.sh，docs round=2726，added=[]）
- meta.round 2726；meta.previousRound 2725；meta.newThisRound=[]；meta.round2726Added=[]；上一轮卡片 newThisRound 标记已清（hoodpixelarmy）；meta.ufCursorR2726 写入（next 250 @GIWAForge）；meta.silentNext=Starknet；meta.mentionsNext=["Starknet","Tape/电路","GIWA"]；meta.mentionsNextRest=["台子/Meme"]

## notify

- notify: false（无真新收录、无新的官号确认 ≤2h 窗口）

## 下一轮轮换

- ufNext: 250 @GIWAForge
- mentionsNext: ["Starknet","Tape/电路","GIWA"]；mentionsNextRest: ["台子/Meme"]
- silentNext: Starknet（"Starknet mint"）

- dsNote: 批量筛选 DeepSeek deepseek-flash：思考开启 finish=length（content 0 字符）→ 思考关闭+json_object 得完整 JSON：admit 2（@fornacia / @UseOddsFi），watch 25，le2h 1（@madang_fun 无钟点）。候选复核：思考开启 finish=length（JSON 截断）→ 思考关闭+json_object：均 reject/watch，le2hNew []。dsFallback=false
- discordPeekDeferred: false（只作对照，本轮未读）
- 异常：① UF 分片 from: 被少数作者刷屏 → user/tweets 逐号补读 50 号：38 成功，12 个 404（@Wheelpadfun @usejackbay @fledgodotfun @DUBBLE_x_chains @DubbllePadX @DualForgeBSC @SealzHood @BNBS_ai @keccaklings @ponzihooks @swiprdotxyz @gobbyrobinhood；只记录，未删名单）。② must4b from: 仅 5 条 → user/tweets 补读 13 号：12 成功，1 个 404（@tapefinancerwa）。③ 准备阶段执行 `python3 scripts/follow_graph_scan.py --help` 时脚本不识别 --help 直接实际运行（01:38 CST）；跑前已备份 follow_graph/，比对底稿仍为 R2725 01:18 CST，结果有效，未重复运行。④ 复制 _r2725_x 脚本后已改为本轮：plan 源 plan_r2725_orig.json、UF 起点 ufCursorR2725.next=200、mentions 本轮 DogeEVM/LayerZero/BTC + 挖矿、静号 BTC。
- pushSha: 4cf0762（数据 commit；RESULT 内 pushSha 于随后小提交补写）
