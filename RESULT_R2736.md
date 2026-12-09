# RESULT R2736

- 时间：2026-12-10 05:09 CST
- 重叠检查：开跑前 git pull 已最新（HEAD=origin/main=3312508 = R2735 RESULT），meta.round=2735，无 R2736 提交、无雷达扫描进程（fetch/follow_graph/deepseek）、_r2736_x 不存在 → 无重叠；推送前再 fetch 确认远端无同轮。
- provider: getxapi（开跑 x_budget ROUND_INTERVAL_MIN=10：共享 stored remaining 192 → mode tight / softCap 10 / minSpend 10 / silentCap 1；用付费 GetXAPI 按 ample 力度扫全栏。未调用共享 X 连接器，未申请审批，xBlocked=false。）
- xBlocked: false
- xReads: 298（共享 0 + GetXAPI 主扫 298：UF user/tweets 逐号 50、必盯 user/tweets 逐号 232、六薄栏独立 KW 6、核心栏 KW 5（含打新）、薄栏 mentions 3（DogeEVM / LayerZero / BTC）、其余 mentions 1（挖矿）；静号 1（DogeEVM user-search "DogeEVM"））。另：men_BTC 1 次 429 后退避 5s 重试成功；关注图谱 70；getxapi me 2。本轮跳过 from: 合并 advanced_search（R2734 教训），全程串行，无并发覆盖。
- remainingBefore: 192（共享）；remaining: 192（共享，本轮未用）；mode: tight（共享）→ GetXAPI ample
- softCap 10 / minSpend 10；silentCap 1（付费仍跑）
- GetXAPI: 开跑 balance_total 32.063 → 收盘 31.695；spendUsdEst≈0.368（含关注图谱 70 次、UF 50 号、必盯 232 号逐号读、men_BTC 429 重试 1 次）。
- ufCursor: 700 @bubbletradin → 749 @ERC8004Markets（50 号，700-749），next=750 @XiangHao91647；片内与薄栏必盯重叠：无（必盯 232 号）
- laneReads: UF user/tweets 50（35 成功 / 15 个 404）；必盯 user/tweets 232（213 成功 / 19 个 404）；六薄栏独立 KW 6 全部跑到（LayerZero / Tape/电路 / GIWA / DogeEVM / BTC / Starknet）；核心栏 5（打新、挖矿、台子/Meme、GO盘、Elysium）；薄栏 mentions DogeEVM / LayerZero / BTC 3；其余 mentions 挖矿 1；静号 DogeEVM user-search 1
- kwDeferred: []

## 新收录

- 0 张。
- DeepSeek 批量筛选（deepseek-flash）：思考开启 finish=length（content 0，推理 6000 tokens 用尽）→ 思考关闭+json_object finish=stop：admit 0，followGraphAdmit 0，silentAdmit 0，le2h []；watch 6：@Rivaly_fun（Elysium testnet 社交预测应用，官号称迁移完成并已上线，非新 mint/发射台）、@FugakuX（Kalos 跨链发射台，$KALOS 已带 CA）、@0xlukewae（第三方描述 OrdiComputers 白名单表单，无价/日期）、@QuantumDog_s（库内）、@DogeEvmos（静号，2022 老 Doge 代币）、@DogeevMurad（静号，个人号）。
- 人工复核：第三方 NFT 列表 @Nolan_xyzz「12 NFT projects」所列 @TwinTownRH / @superslimes / @bullishbearsUP / @Mintsukioo / @brokepilled 均前轮已判 watch，无官号钟点 → 维持 watch；其余所列号库内。关注图谱 big 新增 @dimithiumwallet / @usekhora 为 AI agent 钱包/存储基础设施 → 不收。

## ≤2h 窗口

- 本轮窗口约 05:07–07:07 CST。
- 无新的官号确认 ≤2h 窗口（DS le2h []；本地近 3h/4h 窗口关键词扫描亦无官号钟点）。
- 已通知不重复：Glass Launchpad $GLASS 12-10 01:00 CST（R2720）；Wasteland Skulls WL 12-10 02:00 CST / Public 03:00 CST（R2722）。
- The Manings 03:00 CST、Weens ≈03:45 CST：仅第三方日历，已过。
- Hood Pixel Army free mint 12-10 22:00 CST 官号确认但 >2h；Fido's Friends Club 12-11 22:30/22:59 CST >2h；@secretwiz_rgb 快照 12-15 1PM UTC（21:00 CST）>2h。

## silentAccounts

- ran: true（DogeEVM，scripts/silent_accounts.py plan --round 2736 → userQuery "DogeEVM"）
- GetXAPI user/search 返回 2 个用户（@DogeEvmos 2022 老币、@DogeevMurad 2016 个人空号）
- seen 2 / sentToReview 0 / admitted 0 / skipped 2（too_many_posts 1、not_new 1）

## followGraph

- ran: true（04:56 CST 运行 scripts/follow_graph_scan.py，ok，errors 0，calls 70；跑前备份 follow_graph/ 至 _r2736_x/fg_backup/ = R2735 04:34 CST 状态）
- smart 新增 6（@RayBuckton / @miramurati / @winternet / @Rav_Hedda / @tonyherrera / @build，均为个人/KOL/大厂号 → 不收）；big 新增 76（去重 70），多为新注册空号/个人号/已发币 meme/基础设施（@dimithiumwallet / @usekhora）/老项目（@artblocks_io）；admitted 0

## 软债

- www.canton.network 200；glazecorp.io 429；playground.token.works 200（05:02 CST 探测）→ cantonPadWatch / glazeWatch / tokenWorksPlaygroundWatch lastChecked 2026-12-10 05:09 CST

## 面板

- docsSynced: true（bash scripts/sync_docs_panel.sh，docs round=2736，added=[]）
- meta.round 2736；meta.previousRound 2735；上一轮 newThisRound 已为空；meta.newThisRound=[]；meta.round2736Added=[]；meta.ufCursorR2736 写入（next 750 @XiangHao91647）；meta.silentNext=BTC；meta.mentionsNext=["Starknet","Tape/电路","GIWA"]；meta.mentionsNextRest=["台子/Meme"]
- data.json 按原紧凑格式（separators=(',',':')，ensure_ascii=True）写入，写入前备份 _r2736_x/data_pre_apply_r2736.json

## notify

- notify: false（无真新收录、无新的官号确认 ≤2h 窗口）

## 下一轮轮换

- ufNext: 750 @XiangHao91647
- mentionsNext: ["Starknet","Tape/电路","GIWA"]；mentionsNextRest: ["台子/Meme"]
- silentNext: BTC（"Ordinals mint"）

- dsNote: 批量筛选 DeepSeek deepseek-flash：思考开启 finish=length（content 0）→ 思考关闭+json_object finish=stop：admit 0，watch 6，le2h []，followGraphAdmit []，silentAdmit []。dsFallback=false
- discordPeekDeferred: false（只作对照，本轮未读）
- 异常：① 按 R2734 教训，UF 分片和必盯直接 user/tweets 逐号读，跳过 from: 合并 advanced_search；全部 fetch 串行，无结果覆盖。② UF 50 号：35 成功 / 15 个 404；必盯 232 号：213 成功 / 19 个 404（只记录，未删名单）。③ men_BTC 1 次 429，退避 5s 后重试成功。④ 静号过滤首跑 seen 0：GetXAPI user 对象字段为 userName，silent_accounts.py 只认 username/screen_name/handle；按 R2735 做法规范化字段后重跑 → seen 2。⑤ 无 lane deferred。
- pushSha: 167130e
