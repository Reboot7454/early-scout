# RESULT R2759

- 时间：2026-12-10 13:03 CST
- 重叠检查：开跑 12:50 CST git pull：Already up to date；无 _r2759* 目录、无 UF/必盯/KW/关注图谱雷达进程 → 无重叠，开跑 R2759。进行中 12:53 CST 远端新增 51babef（仅 scripts/x_budget.py：ROUND_INTERVAL_MIN 10→35，雷达节奏改回 35 分钟），data.json 未变。
- provider: getxapi（开跑 x_budget：共享 stored remaining 192 → mode tight / softCap 10 / minSpend 10 / silentCap 1；用付费 GetXAPI 按 ample 力度扫全栏。未调用共享 X 连接器，未申请审批，xBlocked=false。）
- xBlocked: false
- xReads: 296（共享 0 + GetXAPI 主扫 296：UF user/tweets 逐号 50、必盯 user/tweets 逐号 230、六薄栏独立 KW 6、核心栏 KW 5、薄栏 mentions 3（Starknet / Tape/电路 / GIWA）、其余 mentions 1（Elysium）、静号 1（BTC user-search "Ordinals mint"））。另：关注图谱 70（12:51 CST）；候选复核 user/tweets 43 + user/info 16。
- remainingBefore: 192（共享）；remaining: 192（共享，本轮未用）；mode: tight（共享）→ GetXAPI ample
- softCap 10 / minSpend 10；silentCap 1（付费仍跑）
- GetXAPI: 开跑 balance_total 23.264 → 收盘 22.839；spendUsdEst≈0.425（含关注图谱 70 与候选复核约 59 次）。
- ufCursor: 1850 @squeekcrumb → 1899 @Gloamfold（50 号），next=1900 @KToonsNFT；片内与薄栏必盯重叠 2 号（St0cksfun / TapeExit），只在 UF 读一次 → 必盯 230 号
- laneReads: UF user/tweets 50（33 成功 / 17 个 404）；必盯 user/tweets 230（18 段；210 成功 / 20 个 404）；六薄栏独立 KW 6 全部跑到（LayerZero / Tape/电路 / GIWA / DogeEVM / BTC / Starknet）；核心栏 5（打新、挖矿、台子/Meme、GO盘、Elysium，含打新 kwCore）；薄栏 mentions Starknet / Tape/电路 / GIWA 3；其余 mentions Elysium 1；静号 BTC user-search 1
- kwDeferred: []
- admissionRuleApplied: true（实际发送的筛选提示 _r2759_x/ds_prompt.json 经 python3 scripts/ensure_admission_rule.py 打印 admissionRuleApplied=true，提示「规则：」最前面为 ADMISSION_RULE.md 原文，含「没有具体 mint/预售钟点，不能因此不收录」；文案提示 _r2759_x/ds_copy_prompt.json 同样 admissionRuleApplied=true）

## 新收录（5 张，全部 打新，focus:false，links.x 已填）

- Haphys（haphys，打新，@haphys_project，Base/OpenSea）：官号 12-09 23:30 CST「Free mint on @opensea, @base: Mon 14 Dec, 17:00 CET (network fee only)」；来源 Discord alpha-1
- AbesPro（abespro，打新，@AbesProok，Robinhood Chain）：官号 12-08 12:08 CST「888 pros. FREE mint on Robinhood Chain. GTD & FCFS spots available for partner communities」；来源 Discord gap_2
- Lupp（lupp，打新，@luppfun，BNB Chain）：官号 12-09 18:22 CST「Quantum, on BNB Chain. Free mint. All you need is an Agent ID.」；来源 Discord alpha-1-backup
- Haute Gaunt（haute-gaunt，打新，@hautegaunt，Base）：官号 12-10 12:50 CST「Collection 001 drops soon on Base. Follow for the date.」；来源 关注图谱 big 新增
- Santa's List（santas-list，打新，@Naughtyorniceee，OpenSea/链未明）：官号 12-08 23:32 CST「Santa's list is open. Sign your names on the list: https://naughtyornice.lol」；bio「coming soon on @opensea」；来源 Discord gap_3
- 5 个官号均已追加进 meta.userFollowWatch.accounts 末尾（UF 游标不受影响）。

## watch / reject（观察名单按新门槛重新判断）

- @superslimes：bio「Mint soon on @Unvault」；官号 12-09 22:35 CST 联动 PERPs、X 群「Slime Listed」抽奖 → DS 重判 watch（认为缺 mint 时间/白名单开放动作）
- @Mintsukioo：官号「Mintsuki is coming」「the Mintsuki Waifu Society is open」→ DS 重判 watch（认为偏社区开放）
- @QwaddlePad：RH 后量子 NFT launchpad/marketplace，基础设施 → DS watch
- @fomo_bois（Discord alpha-1）官号「FOMO BOIS are on the way」「Soon on RobinhoodCrypto」→ DS watch；@RobinMoomis（alpha-1）「The club is open」→ DS watch；@WizdomNFT_RH（alpha-1-backup）AI agent 申请 → DS watch；@H00dR00st（OwlLfg 列表）GTD 申请 12-04 开、12-06 快照已过 → DS watch；@buisb_ai CAS20 发射台 → DS watch；@Reezrizky1 个人号 → DS watch
- reject：@nooddies_hood / @premonkeys 官号 0 帖；@HypurrM 游戏；@QRUNE_bsc / @SkeletonEther 已开铸；@latticecat_bsc mint 已结束；@EngravedotFun / @Gpufy_RH / @quant_bits 已发币

## ≤2h 窗口

- 本轮窗口 12:50–14:50 CST。
- 无新的官号确认 ≤2h 窗口（DS le2h []；本地时间关键词扫描无新官号钟点）。Haphys 官号 12-14 17:00 CET = 12-15 00:00 CST（>2h）；QuanTroopers（库内）官号 mint 12-10 15:00 UTC = 23:00 CST（>2h）。
- 已通知不重复：Quantum Koala、The Eyes、RATS CheesePad、HOODKIN、Chainbitz、KitzyClubz、DRACHENFLUG、Hoodwale、NEV4、Glass Launchpad、Wasteland Skulls。已知 >2h：Hood Pixel Army free mint 12-10 22:00 CST。

## silentAccounts

- ran: true（BTC，scripts/silent_accounts.py plan --round 2759 → userQuery "Ordinals mint"）
- GetXAPI user/search 返回 20 个用户（has_more=true，不翻页）
- seen 20 / sentToReview 0 / admitted 0 / skipped 20（too_many_posts 18、not_new 2；多为 2023 年前后老 Ordinals 项目）

## followGraph

- ran: true（12:51 CST 运行 python3 scripts/follow_graph_scan.py，ok，errors 0，calls 70；对比底稿 _r2759_x/fg_baseline/ = R2758 收盘快照 12:15 CST）
- last_result 计数 smart 3 / big 96；与底稿快照集合差去重：smart 新增 2（@EngravedotFun 已发币、@TheBelgToken meme 币），big 新增 82（多为空号/个人号/spam；@hautegaunt 收录）→ admitted 1（haute-gaunt）

## Discord 补漏

- discordRawDiff：已运行 python3 scripts/discord_raw_diff.py（开跑 rawFiles=24 pendingNotInLibrary=2324；收录后复跑 pending=2320）
- 优先筛 alpha-1（49）/ alpha-1-backup（62）/ smart-accounts-tracker（144）；gap_*（1551）与 a3_*（518）多为新关注大号的空号，只按关键词抽查
- 用 GetXAPI user/tweets 核实候选官号原创帖后，按新门槛交 DeepSeek 筛
- 本轮从 Discord 已抓取内容收录 4 张：haphys（alpha-1）、abespro（gap_2）、lupp（alpha-1-backup）、santas-list（gap_3）
- raw/ 最新消息时间：a3_1 2026-12-10T04:26Z（12:26 CST）、smart-accounts-tracker 04:21Z（12:21 CST）、alpha-1 03:00Z（11:00 CST）→ 不晚于 R2758 收盘（12:30 CST），无更新抓取 → discordPeekDeferred=true（需父侧浏览器补抓）

## 软债

- www.canton.network 200；glazecorp.io 429；playground.token.works 200（12:58 CST 探测）→ cantonPadWatch / glazeWatch / tokenWorksPlaygroundWatch lastChecked 2026-12-10 13:01 CST

## 面板

- docsSynced: true（bash scripts/sync_docs_panel.sh，docs round=2759，added=5）
- meta.round 2759；meta.previousRound 2758；meta.newThisRound=[haphys, abespro, lupp, haute-gaunt, santas-list]；meta.round2759Added 同；R2758 的 7 张卡 newThisRound=false 并去掉「本轮新」标签
- meta.ufCursorR2759 写入（next 1900 @KToonsNFT）；meta.silentNext=Starknet；meta.mentionsNext=["DogeEVM","LayerZero","BTC"]；meta.mentionsNextRest=["打新"]
- 写入前备份 _r2759_x/data_pre_apply_r2759.json

## notify

- notify: true（5 张真新收录）
- alertMessage:
```
【早期打新雷达 R2759】
本轮新收录 5 个：Haphys（打新/Base·OpenSea，官号公布 12-14 17:00 CET＝12-15 00:00 CST 免费公售，仅网络费）、AbesPro（打新/Robinhood Chain，888 免费 mint，GTD/FCFS）、Lupp（打新/BNB Chain，Agent ID 持有者免费 mint）、Haute Gaunt（打新/Base，1,000 件 1/1 肖像，官号「drops soon」）、Santa's List（打新/OpenSea，官号「Santa's list is open」名单登记）。
其中 4 个来自 Discord 已抓取内容补漏，1 个来自关注图谱。
边界观察 @superslimes（bio「Mint soon on Unvault」）、@Mintsukioo（「is coming」「Waifu Society is open」）本轮 DeepSeek 重判仍列观察。
本轮无新的官号确认 ≤2h 开盘窗口。
面板：https://reboot7454.github.io/early-scout/
```

## 下一轮轮换（R2760 偶数）

- ufNext: 1900 @KToonsNFT
- mentionsNext: ["DogeEVM", "LayerZero", "BTC"]；mentionsNextRest: ["打新"]
- silentNext: Starknet（scripts/silent_accounts.py plan --round 2760 → "Starknet mint"）

- dsNote: DeepSeek deepseek-flash：筛选思考开启 finish=length、content 为空 → 思考关闭 + json_object 成功（admit 5 / watch 9 / reject 3）；文案与 alert 思考关闭 + json_object 成功。dsFallback=false
- 异常：
 1️⃣ UF 分片 1850–1899 内与薄栏必盯重叠 2 号，只在 UF 读一次；必盯 230 号。
 2️⃣ UF 50 号：33 成功 / 17 个 404；必盯 230 号：210 成功 / 20 个 404（只记录未删名单）。
 3️⃣ KW/mentions 15 次全部成功；无 lane deferred。
 4️⃣ 静号 BTC "Ordinals mint" search_users 返回字段为 userName，scripts/silent_accounts.py filter 只认 username → 首次 seen 0；规范化后 seen 20 / skipped 20。
 5️⃣ DS 思考开启 finish=length 无 JSON → 思考关闭 + json_object 成功。
 6️⃣ 观察名单 @superslimes / @Mintsukioo 官号有「Mint soon」「is coming」类预告，DS 仍以「缺可参与入口」列 watch；按 12:12 规则此理由可能偏严，留给用户判断。
 7️⃣ 12:53 CST 远端提交 51babef 把 x_budget 节奏改回 35 分钟（只影响 pacing 估算）。
 8️⃣ 另有并行目录 _dcscreen_20261210/（Discord 筛选，非本轮创建），未改动、未提交。

- pushSha: 4554bb2（数据 + docs + follow_graph + RESULT 同一提交）
