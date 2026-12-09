# RESULT R2721

- 时间：2026-12-10 00:08 CST
- 重叠检查：开跑前 git pull 已最新（HEAD=origin/main=f275f1c = R2720 RESULT），meta.round=2720，_r2721_x 仅有准备阶段关注图谱备份，无雷达扫描进程；推送前再 fetch 确认远端无同轮 → 无重叠。
- provider: getxapi（开跑 x_budget：共享 stored remaining 192 → mode tight / softCap 10 / minSpend 10 / silentCap 1 / ufAccountShard 40；按 2026-12-08 22:22 授权用付费 GetXAPI 按 ample 力度扫全栏。未调用共享 X 连接器，未申请审批，xBlocked=false。）
- xBlocked: false
- xReads: 38（共享 0 + GetXAPI 38 成功读：UF 4（预拆 uf0a/uf0b/uf1a/uf1b）、必盯 18（must0a..must8b；片内 4 个薄栏必盯重叠号 @QuantumCatsNFT/@RGBVOX/@Ordcraft_World/@Zer0LaunchPad 只在 UF 读一次，must 228 = 232-4）、六薄栏独立 KW 6、核心栏 KW 5（含打新）、薄栏 mentions 3（Starknet / Tape/电路 / GIWA）、其余 mentions 1（GO盘）、静号 1（LayerZero user-search "LayerZero OFT"））。另：uf1b 补查 2（重试 1 + 翻页 1，另 1 次翻页 429）、候选复核 review 1（@QuantumDog_s user/tweets）、关注图谱 70 次（准备阶段 23:59 CST，未重跑）、getxapi me 2 次。
- remainingBefore: 192（共享）；remaining: 192（共享，本轮未用）；mode: tight（共享）→ GetXAPI ample
- softCap 10 / minSpend 10；silentCap 1（付费仍跑）
- GetXAPI: 开跑 balance_total 35.799 → 收盘 35.758；spendUsdEst≈0.041（主扫 37、uf1b 补查 2、静号 1、review 1）。关注图谱 23:59 CST 的 70 次发生在本轮开跑 me 之前（R2720 收盘 35.869 → 本轮开跑 35.799）。
- ufCursor: 3046 @TheSchrodingers → 表尾 3087 @UseSyncPad（42 号，3046-3087），wrap，next=0 @RAF_BTC
- laneReads: UF 4；必盯 18；六薄栏独立 KW 6 全部跑到（LayerZero / Tape/电路 / GIWA / DogeEVM / BTC / Starknet）；核心栏 5（打新、挖矿、台子/Meme、GO盘、Elysium）；薄栏 mentions Starknet / Tape/电路 / GIWA 3；其余 mentions GO盘 1；静号 LayerZero user-search 1
- kwDeferred: []

## 新收录

- **Quantum Dogs（@QuantumDog_s，BTC）**，id `quantum-dogs`，focus=false，links.x = https://x.com/QuantumDog_s
  - 官号原帖 2026-12-10 00:00 CST：「Quantum Dogs are here 🐶⚡ 3,333 pixel dog inscriptions on #Bitcoin FREE MINT … 🏆 Your score = your rarity ✍️ Inscribe via Quantum Inscriptions https://quantumdogs.online」 https://x.com/QuantumDog_s/status/2130694174232224040
  - 官号资料：2,608 粉 / 3 帖（另 2 条为 10 月转发 @GameFiLabs），2026-10-22 建号，资料栏网站 quantumdogs.online。
  - 官网 quantumdogs.online 200；公开 API /api/config free=true、open=true、supply=3333；/api/state minted=[]（0 已铸）。
  - DeepSeek：批量筛选思考开启 finish=length（输出开头已列 admit @QuantumDog_s，被截断）→ 思考关闭+json_object 列 watch（“无 mint 时间窗口、无铸造进度，先观察”）；候选复核（思考关闭+json_object）判 admit：免费 mint 已开放、0 已铸，属极早期；小游戏仅决定稀有度，不算“游戏”排除。
- 不收/watch：@clavyschain（Robinhood Chain 后量子金库，12-08 新建 6 推，无窗口 → watch）；@gaplinetrade（Robinhood Chain 配对交易，基础设施 → watch）；@Fatchy_Fun（Bitcoin Rune + Solana 发射，1 推，无窗口 → watch）；@OriginalBlokyz（第三方回顾，raffle 已结束已交付 → 不收）；关注图谱大号新粉丝 63（去重 52）多为个人号/空号，@MyNameJeffCoin（$JEFF Solana meme 已发币）→ 不收。

## ≤2h 窗口

- 本轮窗口约 00:05–02:10 CST。
- 新的官号确认 ≤2h 窗口：无。
- 已通知不重复：Glass Launchpad $GLASS 12-10 01:00 CST（官号 @glasslaunch 原帖，R2720 已通知）；Hoodwale 23:00（R2712）；NEV4 22:00（R2713）；KitzyClubz/DRACHENFLUG 22:00（R2709）；Chainbitz ≈21:49（R2709）；HOODKIN 21:30（R2708）。
- Wasteland Skulls（官号 @Bombadiluss）WL 2026-12-10 02:00 CST：本轮已进入 ≤2h，但本轮信号中仍只有第三方日历（@AZAXYNE 12-09 17:41 CST），无官号原帖 → 不通知。
- 窗口外：rwave $RWAVE 周四 2 PM UTC = 12-10 22:00 CST（库内 @rwavexyz）；The Manings 03:00 CST；Weens on Robinhood ≈03:45 CST。

## silentAccounts

- ran: true（LayerZero，scripts/silent_accounts.py plan --round 2721 → userQuery "LayerZero OFT"）
- GetXAPI user/search 返回 11 个用户；silentCap=1，未另读静号 mentions
- filter：seen 11 / sentToReview 0 / admitted 0 / skipped 11（too_many_posts 6 / not_new 5）

## followGraph

- ran: true（准备阶段 2026-12-09 23:59 CST 误触发运行 scripts/follow_graph_scan.py，ok，errors 0，calls 70；本轮未重跑，使用备份 _r2721_x/fg_last_result_2359.json / fg_snapshot_2359.json，与 follow_graph/ 当前文件一致）
- 与底稿（R2720 23:41）比对：smart 新增 0；big 新增 63，去重 52（binance 23 / solana 20 / ethereum 14 / robinhoodapp 3 / robinhoodcrypto 2 / opensea 1）
- newSmartFollows: 0；newBigFollowers: 63（去重 52）；admitted: 0

## 软债

- www.canton.network 200；glazecorp.io 429；playground.token.works 200（00:07 CST 探测）→ cantonPadWatch / glazeWatch / tokenWorksPlaygroundWatch lastChecked 2026-12-10 00:08 CST

## 面板

- docsSynced: true（bash scripts/sync_docs_panel.sh，docs round=2721，added=['quantum-dogs']）
- meta.round 2721；meta.previousRound 2720；meta.newThisRound=["quantum-dogs"]；meta.round2721Added=["quantum-dogs"]；meta.ufCursorR2721 写入（next 0，wrap true）；meta.silentNext=Elysium；meta.mentionsNext=["DogeEVM","LayerZero","BTC"]；meta.mentionsNextRest=["Elysium"]

## notify

- notify: true（真新收录：Quantum Dogs；推送成功后确认）
- alert:
  【早期打新雷达 R2721】
  新收录：Quantum Dogs（@QuantumDog_s，BTC）— Bitcoin 3,333 枚像素狗铭文，免费 mint 已开放（官网 API 0 已铸），稀有度由小游戏 Quantum Fetch 分数决定。https://x.com/QuantumDog_s
  ≤2h：无新的官号确认窗口；Glass Launchpad $GLASS 12-10 01:00 CST 已在 R2720 通知，不重复；Wasteland Skulls WL 02:00 CST 仍仅第三方日历，不通知。
  面板：https://reboot7454.github.io/early-scout/

## 下一轮轮换

- ufNext: 0 @RAF_BTC（wrap=true）
- mentionsNext: ["DogeEVM","LayerZero","BTC"]；mentionsNextRest: ["Elysium"]
- silentNext: Elysium（"Elysium mint"）

- dsNote: 批量筛选 DeepSeek deepseek-flash：思考开启 finish=length（content 仅 151 字符，开头为 admit @QuantumDog_s，被截断）→ 思考关闭+json_object 得完整 JSON，admit []，watch 5；候选复核（思考关闭+json_object）Quantum Dogs 判 admit。followGraphAdmit []；silentAdmit []；le2h []。dsFallback=false
- discordPeekDeferred: false（只作对照，本轮未读）
- 异常：① 准备阶段误触发关注图谱（23:59 CST），本轮未重跑，沿用备份 diff（newSmart 0 / newBig 63）。② uf1b（UF 尾部 10 号）首次只返回 1 条且 has_more=true；重试仍 1 条；用 next_cursor 翻页首次 429，退避后返回 0 条 → 该 10 号本轮仅读到 @keccakfun 1 条。③ must4b 返回 0 条（has_more=false）。④ 复制 _r2720_x 脚本后 grep 复查：脚本与 plan.json 0 处 _r2720_x / 2720 残留；静号标签 silent_user_layerzero。
- pushSha: 52ae185（数据 commit；RESULT 内 pushSha 于随后小提交补写）
