# RESULT R2722

- 时间：2026-12-10 00:27 CST
- 重叠检查：开跑前 git pull 已最新（HEAD=origin/main=ecb59b4 = R2721 RESULT），meta.round=2721，无 _r2722_x、无 R2722 提交、无雷达扫描进程 → 无重叠；推送前再 fetch 确认远端无同轮。
- provider: getxapi（开跑 x_budget：共享 stored remaining 192 → mode tight / softCap 10 / minSpend 10 / silentCap 1 / ufAccountShard 40；按 2026-12-08 22:22 授权用付费 GetXAPI 按 ample 力度扫全栏。未调用共享 X 连接器，未申请审批，xBlocked=false。）
- xBlocked: false
- xReads: 38（共享 0 + GetXAPI 主扫 37：UF 4（uf0a/uf0b/uf1a/uf1b）、必盯 18（must0a..must8b；片内 10 个薄栏必盯重叠号只在 UF 读一次，must 222 = 232-10）、六薄栏独立 KW 6、核心栏 KW 5（含打新）、薄栏 mentions 3（DogeEVM / LayerZero / BTC）、其余 mentions 1（Elysium）；静号 1（Elysium user-search "Elysium mint"））。另：must4a 补查 2（重试 1 + 翻页 1）、UF user/tweets 逐号补读 50 号（38 成功 + 12 个 404）、must4a user/tweets 补读 12 号 + ≤2h 官号核对 @Bombadiluss 1（共 13）、关注图谱 70 次、getxapi me 2 次。
- remainingBefore: 192（共享）；remaining: 192（共享，本轮未用）；mode: tight（共享）→ GetXAPI ample
- softCap 10 / minSpend 10；silentCap 1（付费仍跑）
- GetXAPI: 开跑 balance_total 35.758 → 收盘 35.585；spendUsdEst≈0.173（含关注图谱 70 次）。
- ufCursor: 0 @RAF_BTC → 49 @PickRush（50 号，0-49），next=50 @PlayMooLand
- laneReads: UF 4（+ user/tweets 补读）；必盯 18（+ must4a user/tweets 补读）；六薄栏独立 KW 6 全部跑到（LayerZero / Tape/电路 / GIWA / DogeEVM / BTC / Starknet）；核心栏 5（打新、挖矿、台子/Meme、GO盘、Elysium）；薄栏 mentions DogeEVM / LayerZero / BTC 3；其余 mentions Elysium 1；静号 Elysium user-search 1
- kwDeferred: []

## 新收录

- 无（DeepSeek admit []）。
- 不收/watch：@encycloquantum（Elysium “Quantum ERA”，CA Soon，3 粉 → watch）；@ElySouls（静号，3333 NFT coming soon on Elysium，无 mint 时间 → watch）；关注图谱 @qryptaquantum（Robinhood Chain 后量子金库，12-09 新建 3 推 → watch）、@usegenesisq（Robinhood Chain 后量子 RWA 发射基础设施 → watch）；@OrdVibeHQ（第三方称 12-15 23:00 CST WL mint，无官号原帖 → watch）；@MagicNetPets（第三方点名，supply/date TBA → watch）。

## ≤2h 窗口

- 本轮窗口约 00:17–02:20 CST。
- **新的官号确认 ≤2h 窗口：Wasteland Skulls（Robinhood Chain，555 枚手绘像素骷髅；官号 @Bombadiluss）** — 官号原帖 2026-12-09 23:00 CST：「3 hours out ⏳ WASTELAND SKULLS · 555 hand-drawn pixel skulls on Robinhood Chain 🎁 Allowlist (free, 1 per wallet): 18:00 UTC / 1:00 PM EST, 1 hour only 💀 Public: 19:00 UTC / 2:00 PM EST · 0.0049 ETH, up to 5 per wallet」 https://x.com/Bombadiluss/status/2130679007829987379 → WL 免费 2026-12-10 02:00 CST（1 小时），Public 03:00 CST。此前各轮仅第三方日历（@AZAXYNE 12-09 17:41 CST），从未通知 → 本轮首次官号确认，通知。DeepSeek le2h：officialConfirmed=true，previouslyNotified=false。
- 已通知不重复：Glass Launchpad $GLASS 12-10 01:00 CST（R2720）；Hoodwale 23:00；NEV4 22:00；KitzyClubz/DRACHENFLUG 22:00；Chainbitz；HOODKIN。
- 窗口外：The Manings 03:00 CST；Weens on Robinhood ≈03:45 CST；rwave 22:00 CST。

## silentAccounts

- ran: true（Elysium，scripts/silent_accounts.py plan --round 2722 → userQuery "Elysium mint"）
- GetXAPI user/search 返回 20 个用户；silentCap=1，未另读静号 mentions
- filter（本地补 username/public_metrics 后）：seen 20 / sentToReview 0 / admitted 0 / skipped 20（too_many_posts 13 / not_new 5 / already_in_library 1 / protected 1）

## followGraph

- ran: true（本轮 00:19 CST 运行 scripts/follow_graph_scan.py，ok，errors 0，calls 70；跑前备份 _r2722_x/fg_backup/）
- 与底稿（R2721 23:59 CST）比对：smart 新增 6；big 新增 77（去重 64；binance 26 / ethereum 17 / solana 17 / robinhoodcrypto 4 / opensea 4 / ponsdotfamily 4 / robinhoodapp 3 / layerzero_core 2）
- newSmartFollows: 6（均为个人/内容号）；newBigFollowers: 77（去重 64）；admitted: 0（DS followGraphAdmit []；项目样号 @qryptaquantum / @usegenesisq → watch）

## 软债

- www.canton.network 200；glazecorp.io 429；playground.token.works 200（00:24 CST 探测）→ cantonPadWatch / glazeWatch / tokenWorksPlaygroundWatch lastChecked 2026-12-10 00:26 CST

## 面板

- docsSynced: true（bash scripts/sync_docs_panel.sh，docs round=2722，added=[]）
- meta.round 2722；meta.previousRound 2721；meta.newThisRound=[]；meta.round2722Added=[]；上一轮 quantum-dogs 的 newThisRound 已清；meta.ufCursorR2722 写入（next 50 @PlayMooLand）；meta.silentNext=Tape/电路；meta.mentionsNext=["Starknet","Tape/电路","GIWA"]；meta.mentionsNextRest=["GO盘"]

## notify

- notify: true（新的官号确认 ≤2h 窗口：Wasteland Skulls WL 02:00 CST，官号 @Bombadiluss 原帖）
- alert:
  【早期打新雷达 R2722】
  面板：https://reboot7454.github.io/early-scout/
  本轮结论：无新收录（DeepSeek 筛选 admit 为空；watch：@encycloquantum、@ElySouls、@qryptaquantum、@usegenesisq、@OrdVibeHQ、@MagicNetPets 均无官号窗口）。
  新官号确认（≤2h）：Wasteland Skulls（Robinhood Chain，555 枚手绘像素骷髅；@Bombadiluss 原帖 2026-12-09 23:00 CST）。WL 免费 2026-12-10 02:00 CST（1 per wallet，1 小时）；Public 03:00 CST，0.0049 ETH，up to 5 per wallet。此前仅第三方日历，本轮首次官号确认：https://x.com/Bombadiluss/status/2130679007829987379
  已通知不重复：Glass Launchpad $GLASS 12-10 01:00 CST（R2720）。
  窗口外：The Manings 03:00 CST、Weens on Robinhood ≈03:45 CST（仅第三方日历）。

## 下一轮轮换

- ufNext: 50 @PlayMooLand
- mentionsNext: ["Starknet","Tape/电路","GIWA"]；mentionsNextRest: ["GO盘"]
- silentNext: Tape/电路（"TapeOut"）

- dsNote: 批量筛选 DeepSeek deepseek-flash：思考开启 finish=length（content 0 字符，推理 6000 tokens 用尽）→ 思考关闭+json_object 得完整 JSON：admit []，watch 6，le2h 1（Wasteland Skulls 官号确认），followGraphAdmit []，silentAdmit []。alert 文案由 DeepSeek（思考开启，finish=stop）生成。dsFallback=false
- discordPeekDeferred: false（只作对照，本轮未读）
- 异常：① UF 分片 from: 查询 uf0a/uf0b 被 @Ord_Dropz（18/20）/ @HeroesElysium（17/20）刷屏，作者覆盖低 → 用 user/tweets 逐号补读 UF 50 号：38 成功，12 个 404（@safureload @BuildNBuild_ai @agentpandaonbnb @Seethebsc @Charzardxpox @LuckyAgent_bsc @BiAnRen_AI @Agentrocksclub @TapeFractal @sunrigfun @mobster_meme @kaAgents；疑似改名/停用，未处理）。② must4a（Tape/电路 必盯 12 号）首次仅 1 条且 has_more=true；重试仍 1 条；翻页 1 条（均 @owlgatecli）→ 改用 user/tweets 逐号补读 12 号，全部成功；补读内容均为旧帖，无新信号。③ silent filter 首次 seen=0：GetXAPI 用户对象字段为 userName/tweets，脚本只认 username/public_metrics → 本地补字段后 seen 20。④ 复制 _r2721_x 脚本后 silent_users.py 仍残留 _r2721_x（首次 cp 时被并发改动覆盖），已修正；其余脚本 0 残留。
- pushSha: fa4ee88（数据 commit；RESULT 内 pushSha 于随后小提交补写）
