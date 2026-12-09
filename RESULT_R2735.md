# RESULT R2735

- 时间：2026-12-10 04:46 CST
- 重叠检查：开跑前 git pull 已最新（HEAD=origin/main=2a590d5 = R2734 RESULT），meta.round=2734，无 R2735 提交、无雷达扫描进程（fetch/follow_graph/deepseek）、_r2735_x 不存在 → 无重叠；推送前再 fetch 确认远端无同轮。
- provider: getxapi（开跑 x_budget ROUND_INTERVAL_MIN=10：共享 stored remaining 192 → mode tight / softCap 10 / minSpend 10 / silentCap 1；用付费 GetXAPI 按 ample 力度扫全栏。未调用共享 X 连接器，未申请审批，xBlocked=false。）
- xBlocked: false
- xReads: 297（共享 0 + GetXAPI 主扫 296：UF user/tweets 逐号 50、必盯 user/tweets 逐号 231、六薄栏独立 KW 6、核心栏 KW 5（含打新）、薄栏 mentions 3（Starknet / Tape/电路 / GIWA）、其余 mentions 1（打新）；静号 1（GIWA user-search "GIWA launch"））。另：静号 user-search 重复调用 1 次（同 query 结果一致）；候选复核 user/tweets 4（@ElystersAgents / @TwinTownRH / @Mintsukioo / @bullishbearsUP）；关注图谱 70；getxapi me 2。本轮跳过 from: 合并 advanced_search（R2734 教训：覆盖低），全程串行，无并发覆盖。
- remainingBefore: 192（共享）；remaining: 192（共享，本轮未用）；mode: tight（共享）→ GetXAPI ample
- softCap 10 / minSpend 10；silentCap 1（付费仍跑）
- GetXAPI: 开跑 balance_total 32.435 → 收盘 32.063；spendUsdEst≈0.372（含关注图谱 70 次、UF 50 号、必盯 231 号逐号读、静号重复 1 次、复核 4 次）。
- ufCursor: 650 @DropMinters → 699 @GAMA_GIWA（50 号，650-699），next=700 @bubbletradin；片内与薄栏必盯重叠：@GAMA_GIWA（在 UF 分片读，已从必盯去掉，必盯 231 号）
- laneReads: UF user/tweets 50（36 成功 / 14 个 404）；必盯 user/tweets 231（212 成功 / 19 个 404）；六薄栏独立 KW 6 全部跑到（LayerZero / Tape/电路 / GIWA / DogeEVM / BTC / Starknet）；核心栏 5（打新、挖矿、台子/Meme、GO盘、Elysium）；薄栏 mentions Starknet / Tape/电路 / GIWA 3；其余 mentions 打新 1；静号 GIWA user-search 1
- kwDeferred: []

## 新收录

- 0 张。
- DeepSeek 批量筛选（deepseek-flash）：思考开启 finish=length（content 0，推理 6000 tokens 用尽）→ 思考关闭+json_object finish=stop：admit 0，followGraphAdmit 0，silentAdmit 0，le2h []；watch 5：@Arco_Fi（GIWA 韩国 RWA/储蓄，第三方提及）、@DeSpellApp（GIWA testnet 对话式 DeFi）、@Baro_Quest（GIWA TG 情绪看板，第三方）、@giwapunk（库内）、@OrdVibeHQ（第三方称 12-15 23:00 CST WL mint）。
- 人工复核：@ElystersAgents（Elysium AI 交易 agent 产品，基础设施，无 mint 窗口 → 不收）；第三方 NFT 列表 @Nolan_xyzz 点名的 @TwinTownRH（官号 WL 开放、Robinhood Chain 免费 mint，无钟点）、@Mintsukioo（官号「Mintsuki is coming」，无钟点）、@bullishbearsUP（官号 GTD 免费 mint 申请，coming soon，无钟点）→ 维持 watch（前轮已判 watch，未入库）。

## ≤2h 窗口

- 本轮窗口约 04:46–06:46 CST。
- 无新的官号确认 ≤2h 窗口（DS le2h []；本地近 4h 窗口关键词扫描亦无官号钟点）。
- 已通知不重复：Glass Launchpad $GLASS 12-10 01:00 CST（R2720）；Wasteland Skulls WL 12-10 02:00 CST / Public 03:00 CST（R2722）。
- The Manings 03:00 CST、Weens ≈03:45 CST：仅第三方日历，已过。
- Hood Pixel Army free mint 12-10 22:00 CST 官号确认但 >2h；Fido's Friends Club 12-11 22:30/22:59 CST >2h。

## silentAccounts

- ran: true（GIWA，scripts/silent_accounts.py plan --round 2735 → userQuery "GIWA launch"）
- GetXAPI user/search 返回 1 个用户（@VordaLaunch，库内）
- seen 1 / sentToReview 0 / admitted 0 / skipped 1（already_in_library 1）

## followGraph

- ran: true（04:34 CST 运行 scripts/follow_graph_scan.py，ok，errors 0，calls 70；跑前备份 follow_graph/ 至 _r2735_x/fg_backup/ = R2734 04:08 CST 状态）
- smart 新增 4（@lucainweb3 / @wayofhustle / @mayamaster / @IbraTheDabra，均为个人/KOL 号 → 不收）；big 新增 75（去重后合计 71），多为当日新注册空号/个人号/Solana 已发币 meme/基础设施；admitted 0

## 软债

- www.canton.network 200；glazecorp.io 429；playground.token.works 200（04:37 CST 探测）→ cantonPadWatch / glazeWatch / tokenWorksPlaygroundWatch lastChecked 2026-12-10 04:46 CST

## 面板

- docsSynced: true（bash scripts/sync_docs_panel.sh，docs round=2735，added=[]）
- meta.round 2735；meta.previousRound 2734；上一轮 newThisRound 已为空；meta.newThisRound=[]；meta.round2735Added=[]；meta.ufCursorR2735 写入（next 700 @bubbletradin）；meta.silentNext=DogeEVM；meta.mentionsNext=["DogeEVM","LayerZero","BTC"]；meta.mentionsNextRest=["挖矿"]
- data.json 按原紧凑格式（separators=(',',':')，ensure_ascii=True）写入，写入前备份 _r2735_x/data_pre_apply_r2735.json；git diff 仅 1 行

## notify

- notify: false（无真新收录、无新的官号确认 ≤2h 窗口）

## 下一轮轮换

- ufNext: 700 @bubbletradin
- mentionsNext: ["DogeEVM","LayerZero","BTC"]；mentionsNextRest: ["挖矿"]
- silentNext: DogeEVM

- dsNote: 批量筛选 DeepSeek deepseek-flash：思考开启 finish=length（content 0）→ 思考关闭+json_object finish=stop：admit 0，watch 5，le2h []，followGraphAdmit []，silentAdmit []。dsFallback=false
- discordPeekDeferred: false（只作对照，本轮未读）
- 异常：① 按 R2734 教训，UF 分片和必盯直接 user/tweets 逐号读，跳过 from: 合并 advanced_search；全部 fetch 串行（关注图谱为独立脚本写 follow_graph/，不写 getxapi_raw.json），无结果覆盖。② UF 50 号：36 成功 / 14 个 404；必盯 231 号：212 成功 / 19 个 404（只记录，未删名单）；必盯 @Giwatron 一次瞬时错误（status None）自动重试后成功（10 帖）。③ 静号 user-search "GIWA launch" 误重复调用 1 次（多花约 $0.001），两次均只返回 1 个用户 @VordaLaunch（库内）。④ 无 429/503，无 lane deferred。
- pushSha: 3ea7dc1
