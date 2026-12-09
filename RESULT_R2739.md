# RESULT R2739

- 时间：2026-12-10 06:24 CST
- 重叠检查：开跑前 git pull 已最新（HEAD=origin/main=304b9ef = R2738 RESULT），meta.round=2738，无 R2739 提交、无雷达扫描进程；推送前再 fetch 确认远端无同轮 → 无重叠。
- provider: getxapi（开跑 x_budget ROUND_INTERVAL_MIN=10：共享 stored remaining 192 → mode tight / softCap 11 / minSpend 11 / silentCap 1；用付费 GetXAPI 按 ample 力度扫全栏。未调用共享 X 连接器，未申请审批，xBlocked=false。）
- xBlocked: false
- xReads: 297（共享 0 + GetXAPI 主扫 296：UF user/tweets 逐号 50、必盯 user/tweets 逐号 231、六薄栏独立 KW 6、核心栏 KW 5、薄栏 mentions 3（Starknet / Tape/电路 / GIWA）、其余 mentions 1（Elysium）；静号 1（打新 user-search "fair mint"））。另：关注图谱 06:09 CST 已捕获 70；getxapi me 2。无 429。
- remainingBefore: 192（共享）；remaining: 192（共享，本轮未用）；mode: tight（共享）→ GetXAPI ample
- softCap 11 / minSpend 11；silentCap 1（付费仍跑）
- GetXAPI: 开跑 balance_total 30.819（06:12 CST）→ 收盘 30.522；spendUsdEst≈0.297（不含 06:09 CST 关注图谱 70 次，该次在开跑余额读取之前）。
- ufCursor: 850 @Oddwings_ → 899 @elywatch（50 号，850-899），next=900 @ditherglyphs；片内与薄栏必盯重叠：@narupay_com（在 UF 分片读，已从必盯去掉，必盯 231 号）
- laneReads: UF user/tweets 50（33 成功 / 17 个 404）；必盯 user/tweets 231（212 成功 / 19 个 404）；六薄栏独立 KW 6 全部跑到（LayerZero / Tape/电路 / GIWA / DogeEVM / BTC / Starknet）；核心栏 5（打新、挖矿、台子/Meme、GO盘、Elysium）；薄栏 mentions Starknet / Tape/电路 / GIWA 3；其余 mentions Elysium 1；静号 打新 user-search 1
- kwDeferred: []

## 新收录

- 0 张。
- DeepSeek 批量筛选（deepseek-flash）：思考开启 finish=length（content 0，推理 6000 tokens 用尽）→ 思考关闭+json_object finish=stop：admit 0，followGraphAdmit 0，silentAdmit 0，le2h []；watch 27（多为前轮维持 watch / 第三方 NFT 列表点名 / 已带 CA 上线）。
- 人工复核：@useCraftpad（CraftPad 自定义发射台，官号称 is live，3 粉，无窗口）→ watch；@ZeroKnownHQ 基础设施 → 不收；@OuraniaClick / @wsbdotcom_ / @Elyroute 已带 CA 上线 → 不收。

## ≤2h 窗口

- 本轮窗口 06:21–08:21 CST。
- 无新的官号确认 ≤2h 窗口（DS le2h []；本地窗口关键词扫描亦无官号钟点）。
- 已通知不重复：Glass Launchpad $GLASS 12-10 01:00 CST（R2720）；Wasteland Skulls WL 12-10 02:00 CST / Public 03:00 CST（R2722）。已知 >2h：Hood Pixel Army free mint 12-10 22:00 CST。

## silentAccounts

- ran: true（打新，scripts/silent_accounts.py plan --round 2739 → userQuery "fair mint"）
- GetXAPI user/search 返回 20 个用户（多为老号/已发币/个人号）
- seen 20 / sentToReview 0 / admitted 0 / skipped 20（too_many_posts 8、not_new 12）

## followGraph

- ran: true（06:09 CST 已捕获；本轮未再运行 scripts/follow_graph_scan.py，直接用 _r2739_x/fg_0609/ 相对 R2738 06:01 CST 底稿的结果）
- smart 新增 0；big 新增 21（去重 20）→ 不收；admitted 0

## 软债

- www.canton.network 200；glazecorp.io 429；playground.token.works 200（06:13 CST 探测）→ cantonPadWatch / glazeWatch / tokenWorksPlaygroundWatch lastChecked 2026-12-10 06:24 CST

## 面板

- docsSynced: true（bash scripts/sync_docs_panel.sh，docs round=2739，added=[]）
- meta.round 2739；meta.previousRound 2738；上一轮 newThisRound 已为空；meta.newThisRound=[]；meta.round2739Added=[]；meta.ufCursorR2739 写入（next 900 @ditherglyphs）；meta.silentNext=挖矿；meta.mentionsNext=["DogeEVM","LayerZero","BTC"]；meta.mentionsNextRest=["打新"]
- data.json 按原紧凑格式（separators=(',',':')，ensure_ascii=True）写入，写入前备份 _r2739_x/data_pre_apply_r2739.json

## notify

- notify: false（无真新收录、无新的官号确认 ≤2h 窗口）

## 下一轮轮换

- ufNext: 900 @ditherglyphs
- mentionsNext: ["DogeEVM","LayerZero","BTC"]；mentionsNextRest: ["打新"]
- silentNext: 挖矿（"GPU mine"）

- dsNote: 批量筛选 DeepSeek deepseek-flash：思考开启 finish=length（content 0）→ 思考关闭+json_object finish=stop：admit 0，watch 27，le2h []，followGraphAdmit []，silentAdmit []。dsFallback=false
- discordPeekDeferred: false（只作对照，本轮未读）
- 异常：① UF 分片和必盯直接 user/tweets 逐号读；UF、必盯、KW/mentions 并行但写不同文件。② UF 50 号 17 个 404；必盯 231 号 19 个 404（同 R2738）。③ 关注图谱用 06:09 CST 已捕获结果，本轮未再跑。④ DS 思考开启 finish=length → 思考关闭 + json_object 重试成功。⑤ 无 lane deferred。
- pushSha: （见下方提交后补记）
