# RESULT R2737

- 时间：2026-12-10 05:39 CST
- 重叠检查：开跑前 git pull 已最新（HEAD=origin/main=d2b4b92 = R2736 RESULT），meta.round=2736，无 R2737 提交、无雷达扫描进程（fetch/follow_graph/deepseek/silent_accounts/getxapi）、_r2737_x 不存在 → 无重叠；推送前再 fetch 确认远端无同轮。
- provider: getxapi（开跑 x_budget ROUND_INTERVAL_MIN=10：共享 stored remaining 192 → mode tight / softCap 10 / minSpend 10 / silentCap 1；用付费 GetXAPI 按 ample 力度扫全栏。未调用共享 X 连接器，未申请审批，xBlocked=false。）
- xBlocked: false
- xReads: 298（共享 0 + GetXAPI 主扫 298：UF user/tweets 逐号 50、必盯 user/tweets 逐号 232、六薄栏独立 KW 6、核心栏 KW 5（含打新）、薄栏 mentions 3（Starknet / Tape/电路 / GIWA）、其余 mentions 1（台子/Meme）；静号 1（BTC user-search "Ordinals mint"））。另：kwthin_BTC 1 次 429 后退避 5s 重试成功；关注图谱 70；getxapi me 2。本轮跳过 from: 合并 advanced_search（R2734/R2736 教训），全程串行，无并发覆盖。
- remainingBefore: 192（共享）；remaining: 192（共享，本轮未用）；mode: tight（共享）→ GetXAPI ample
- softCap 10 / minSpend 10；silentCap 1（付费仍跑）
- GetXAPI: 开跑 balance_total 31.695 → 收盘 31.327；spendUsdEst≈0.368（含关注图谱 70 次、UF 50 号、必盯 232 号逐号读、kwthin_BTC 429 重试 1 次）。
- ufCursor: 750 @XiangHao91647 → 799 @PayphoneNFT（50 号，750-799），next=800 @Variant_nft；片内与薄栏必盯重叠：无（必盯 232 号）
- laneReads: UF user/tweets 50（35 成功 / 15 个 404）；必盯 user/tweets 232（213 成功 / 19 个 404）；六薄栏独立 KW 6 全部跑到（LayerZero / Tape/电路 / GIWA / DogeEVM / BTC / Starknet）；核心栏 5（打新、挖矿、台子/Meme、GO盘、Elysium）；薄栏 mentions Starknet / Tape/电路 / GIWA 3；其余 mentions 台子/Meme 1；静号 BTC user-search 1
- kwDeferred: []

## 新收录

- 0 张。
- DeepSeek 批量筛选（deepseek-flash）：思考开启 finish=length（content 0，推理 6000 tokens 用尽）→ 思考关闭+json_object finish=stop：admit 0，followGraphAdmit 0，silentAdmit 0，le2h []；watch 231（绝大多数为库内号、第三方 NFT 列表、喊单/闲聊），前列：@FugakuX（Kalos 已带 CA）、@Rivaly_fun（Elysium testnet 已上线）、@0xlukewae（OrdiComputers 白名单无价/日期）、@nuloraio / @GobzPunk / @vibevibefun（库内）。
- 人工复核：@KrasTod 称 Elyon Launchpad 首个预售 PandaBuck 已 LIVE → @Elyon_Chain 库内（elyonpad），不收；第三方 NFT 列表 @Nolan_xyzz 再点名 @TwinTownRH / @superslimes / @bullishbearsUP / @Mintsukioo / @brokepilled → 维持 watch。

## ≤2h 窗口

- 本轮窗口约 05:18–07:18 CST。
- 无新的官号确认 ≤2h 窗口（DS le2h []；本地近 4h 窗口关键词扫描亦无官号钟点）。
- 已通知不重复：Glass Launchpad $GLASS 12-10 01:00 CST（R2720）；Wasteland Skulls WL 12-10 02:00 CST / Public 03:00 CST（R2722）。
- Hood Pixel Army free mint 12-10 22:00 CST 官号确认但 >2h；Fido's Friends Club 12-11 22:30/22:59 CST >2h；@secretwiz_rgb 快照 12-15 1PM UTC（21:00 CST）>2h；@OrdVibeHQ 第三方称 12-15 23:00 CST WL mint >2h。

## silentAccounts

- ran: true（BTC，scripts/silent_accounts.py plan --round 2737 → userQuery "Ordinals mint"）
- GetXAPI user/search 返回 20 个用户（多为 2023 前后 Ordinals 老合集）
- seen 20 / sentToReview 0 / admitted 0 / skipped 20（too_many_posts 18、not_new 2）

## followGraph

- ran: true（05:32 CST 运行 scripts/follow_graph_scan.py，ok，errors 0，calls 70；跑前备份 follow_graph/ 至 _r2737_x/fg_backup/ = R2736 04:56 CST 状态）
- smart 新增 5（非库内 4：@benjitaylor / @0xinternetchild / @52Hz_eth / @yashgodiwala，个人/KOL → 不收；@runtensorgrid 库内）；big 新增 92（去重 86），多为新注册空号/僵尸号/已发币 meme（@QPEPE_ETH / @gavelbidfun）/基础设施（@Agentvlad_）；admitted 0

## 软债

- www.canton.network 200；glazecorp.io 429；playground.token.works 200（05:20 CST 探测）→ cantonPadWatch / glazeWatch / tokenWorksPlaygroundWatch lastChecked 2026-12-10 05:39 CST

## 面板

- docsSynced: true（bash scripts/sync_docs_panel.sh，docs round=2737，added=[]）
- meta.round 2737；meta.previousRound 2736；上一轮 newThisRound 已为空；meta.newThisRound=[]；meta.round2737Added=[]；meta.ufCursorR2737 写入（next 800 @Variant_nft）；meta.silentNext=Starknet；meta.mentionsNext=["DogeEVM","LayerZero","BTC"]；meta.mentionsNextRest=["GO盘"]
- data.json 按原紧凑格式（separators=(',',':')，ensure_ascii=True）写入，写入前备份 _r2737_x/data_pre_apply_r2737.json

## notify

- notify: false（无真新收录、无新的官号确认 ≤2h 窗口）

## 下一轮轮换

- ufNext: 800 @Variant_nft
- mentionsNext: ["DogeEVM","LayerZero","BTC"]；mentionsNextRest: ["GO盘"]
- silentNext: Starknet（"Starknet mint"）

- dsNote: 批量筛选 DeepSeek deepseek-flash：思考开启 finish=length（content 0）→ 思考关闭+json_object finish=stop：admit 0，watch 231，le2h []，followGraphAdmit []，silentAdmit []。dsFallback=false
- discordPeekDeferred: false（只作对照，本轮未读）
- 异常：① 按 R2734/R2736 教训，UF 分片和必盯直接 user/tweets 逐号读，跳过 from: 合并 advanced_search；全部 fetch 串行，无结果覆盖。② UF 50 号：35 成功 / 15 个 404；必盯 232 号：213 成功 / 19 个 404（只记录，未删名单）。③ kwthin_BTC 1 次 429，退避 5s 后重试成功。④ 静号过滤首跑 seen 20 全 posts_unknown：GetXAPI user 对象无 public_metrics，帖数在 tweets 字段；补 public_metrics.tweet_count / created_at 后重跑 → too_many_posts 18、not_new 2。⑤ DS 思考开启 finish=length → 思考关闭 + json_object 重试成功。⑥ 无 lane deferred。
- pushSha: （见下方提交后补记）
