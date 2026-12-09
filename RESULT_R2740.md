# RESULT R2740

- 时间：2026-12-10 06:39 CST
- 重叠检查：开跑前 git pull 已最新（HEAD=origin/main=60feeb4 = R2739 RESULT），meta.round=2739，无 R2740 提交、无雷达扫描进程；推送前再 fetch 确认远端无同轮 → 无重叠。
- provider: getxapi（开跑 x_budget ROUND_INTERVAL_MIN=10：共享 stored remaining 192 → mode tight / softCap 12 / minSpend 12 / silentCap 1；用付费 GetXAPI 按 ample 力度扫全栏。未调用共享 X 连接器，未申请审批，xBlocked=false。）
- xBlocked: false
- xReads: 295（共享 0 + GetXAPI 主扫 294：UF user/tweets 逐号 50、必盯 user/tweets 逐号 229、六薄栏独立 KW 6、核心栏 KW 5、薄栏 mentions 3（DogeEVM / LayerZero / BTC）、其余 mentions 1（打新）；静号 1（挖矿 user-search "GPU mine"））。另：本轮实际运行关注图谱 70；getxapi me 2。无 429。
- remainingBefore: 192（共享）；remaining: 192（共享，本轮未用）；mode: tight（共享）→ GetXAPI ample
- softCap 12 / minSpend 12；silentCap 1（付费仍跑）
- GetXAPI: 开跑 balance_total 30.522 → 收盘 30.157；spendUsdEst≈0.365（含本轮关注图谱 70 次）。
- ufCursor: 900 @ditherglyphs → 949 @DOGEKINGlol（50 号，900-949），next=950 @bianjiayou；片内与薄栏必盯重叠：@JoseonFun / @DogeOSExchange / @MulleProtocol（在 UF 分片读，已从必盯去掉，必盯 229 号）
- laneReads: UF user/tweets 50（36 成功 / 14 个 404）；必盯 user/tweets 229（210 成功 / 19 个 404）；六薄栏独立 KW 6 全部跑到（LayerZero / Tape/电路 / GIWA / DogeEVM / BTC / Starknet）；核心栏 5（打新、挖矿、台子/Meme、GO盘、Elysium）；薄栏 mentions DogeEVM / LayerZero / BTC 3；其余 mentions 打新 1；静号 挖矿 user-search 1
- kwDeferred: []

## 新收录

- 0 张。
- DeepSeek 批量筛选（deepseek-flash）：思考开启 finish=length（content 0，推理 6000 tokens 用尽）→ 思考关闭+json_object finish=stop：admit 0，followGraphAdmit 0，silentAdmit 0，le2h []；watch 19（多为前轮维持 watch / 第三方 NFT 列表点名 / 关注图谱基础设施）。
- 人工复核：关注图谱 @usearca / @kurbclub / @squilletapp 基础设施 → watch；@LoxoStravos RH NFT 宇宙无钟点 → watch；@kitsuf0x Solana meme → 不收；静号 @Mine_GPU 带 CA → 不收；@TheEyesBTC 库内，官号宣布暂停 mint。

## ≤2h 窗口

- 本轮窗口 06:28–08:28 CST。
- 无新的官号确认 ≤2h 窗口（DS le2h []；本地窗口关键词扫描亦无官号钟点）。
- 已通知不重复：Glass Launchpad $GLASS 12-10 01:00 CST（R2720）；Wasteland Skulls WL 12-10 02:00 CST / Public 03:00 CST（R2722）。已知 >2h：Hood Pixel Army free mint 12-10 22:00 CST。

## silentAccounts

- ran: true（挖矿，scripts/silent_accounts.py plan --round 2740 → userQuery "GPU mine"）
- GetXAPI user/search 返回 20 个用户
- seen 20 / sentToReview 1（@Mine_GPU，bio 带 CA pump → 不收）/ admitted 0 / skipped 19（too_many_posts 10、not_new 7、no_product_signal 1、already_in_library 1）

## followGraph

- ran: true（本轮 06:28 CST 实际运行 scripts/follow_graph_scan.py，ok，errors 0，calls 70；对比 R2739 06:09 CST 底稿）
- smart 新增 6（@kalosfun 库内；其余个人/KOL）；big 新增 48（去重 43）→ 不收；admitted 0

## 软债

- www.canton.network 200；glazecorp.io 429；playground.token.works 200（06:30 CST 探测）→ cantonPadWatch / glazeWatch / tokenWorksPlaygroundWatch lastChecked 2026-12-10 06:38 CST

## 面板

- docsSynced: true（bash scripts/sync_docs_panel.sh，docs round=2740，added=[]）
- meta.round 2740；meta.previousRound 2739；meta.newThisRound=[]；meta.round2740Added=[]；meta.ufCursorR2740 写入（next 950 @bianjiayou）；meta.silentNext=台子/Meme；meta.mentionsNext=["Starknet","Tape/电路","GIWA"]；meta.mentionsNextRest=["挖矿"]
- data.json 按原紧凑格式（separators=(',',':')，ensure_ascii=True）写入，写入前备份 _r2740_x/data_pre_apply_r2740.json

## notify

- notify: false（无真新收录、无新的官号确认 ≤2h 窗口）

## 下一轮轮换

- ufNext: 950 @bianjiayou
- mentionsNext: ["Starknet","Tape/电路","GIWA"]；mentionsNextRest: ["挖矿"]
- silentNext: 台子/Meme（"launchpad"）

- dsNote: 批量筛选 DeepSeek deepseek-flash：思考开启 finish=length（content 0）→ 思考关闭+json_object finish=stop：admit 0，watch 19，le2h []，followGraphAdmit []，silentAdmit []。dsFallback=false
- discordPeekDeferred: false（只作对照，本轮未读）
- 异常：① UF 分片和必盯直接 user/tweets 逐号读；UF、必盯、KW/mentions、静号并行但写不同文件。② UF 50 号 14 个 404；必盯 229 号 19 个 404（同 R2739）。③ 关注图谱本轮实际运行（06:28 CST）；该脚本带 --help 也会直接执行。④ 静号 filter 首次 seen 0（用户对象只有 userName）→ 补 username/screen_name 后 seen 20。⑤ DS 思考开启 finish=length → 思考关闭 + json_object 重试成功。⑥ 无 lane deferred。
- pushSha: （见下方提交后补记）
