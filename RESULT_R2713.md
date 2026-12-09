# RESULT R2713

- 时间：2026-12-09 22:04 CST
- 重叠检查：开跑前 git pull 已最新，meta.round=2712，无 _r2713_x；收工前再 fetch，远端仍停在 78367b7 → 无重叠。
- provider: getxapi（开跑 x_budget：共享 stored remaining 192 → mode tight / softCap 10 / minSpend 10 / silentCap 1 / ufAccountShard 40；按用户 2026-12-08 22:22 授权立刻用付费 GetXAPI 按 ample 力度扫全栏。未调用共享 X 连接器，未申请审批，xBlocked=false。）
- xBlocked: false
- xReads: 38（共享 0 + GetXAPI 38 成功读：UF 4（uf0/uf1 整批 502/超时 → 预拆 uf0a/uf0b、uf1a/uf1b 成功）、必盯 18（must0a..must8b，must4b 返回 0 帖，同 R2711/R2712）、六薄栏独立 KW 6、核心栏 KW 5、薄栏 mentions 3（Starknet / Tape/电路 / GIWA）、其余 mentions 1（GO盘）、静号 1（GIWA user-search；静号 mentions 与薄栏 mentions GIWA 同 query，复用 men_GIWA 结果，不重复读））。advanced_search 失败尝试 502×8、超时×6，退避 5/15/30/60s 后拆半批成功。另关注图谱 70 次（21:47 CST 本轮实际运行）。
- remainingBefore: 192（共享）；remaining: 192（共享，本轮未用）；mode: tight（共享）→ GetXAPI ample
- softCap 10 / minSpend 10；silentCap 1（付费仍跑）
- GetXAPI: 开跑 balance_total 36.881 → 收工 36.773；spendUsdEst≈0.108（含关注图谱 70 次≈0.07、主扫/拆分、静号 1）
- ufCursor: 2646 @BIG2027coin → 2696 @elypsisxyz（50 号，2646-2695，末号 @usereside；片内无薄栏必盯重叠）
- laneReads: UF 4；必盯 18；六薄栏独立 KW 6 全部跑到（LayerZero / Tape/电路 / GIWA / DogeEVM / BTC / Starknet）；核心栏 5（打新、挖矿、台子/Meme、GO盘、Elysium）；薄栏 mentions Starknet / Tape/电路 / GIWA 3；其余 mentions GO盘 1；静号 GIWA user-search 1（mentions 复用）
- kwDeferred: []

## 新收录

- 无。DeepSeek 批量筛选 admit=[]；候选复核无 admit。
- 不收/watch：关注图谱聪明号新增 @Index_inds（房地产基础设施 skip）、@BeinDeFi / @LH_exe（个人号 skip）；@Qroot_（BTC 量子/BIP-360 新号）、@uselatxagent（后量子 agentic 股票交易，新号）→ watch；第三方「Early NFT」列表（@weingfo）点名的 @Quantum_hood / @OrdiComputers / @TheShonenSaga / @Nobodies_RH / @bullishbearsUP / @Hashheadss / @Piglets_hq / @Zequoiahq / @Mintsukioo / @brokepilled / @gremlinzz_co / @StarkQuanta 均无官号自述 → watch；@MagicNetPets / @Quantum_koala01 → watch；@astrow_xyz（R2711 已判已发币）。

## ≤2h 窗口

- 本轮窗口 22:00–2026-12-10 00:00 CST。
- **新的（官号确认、此前未通知）≤2h 窗口：NEV4（@nev4_xyz，库内 nev4，Elysium 生态，Montra）$NEV4 上线 22:00 CST = 14:00 UTC。** 官号原帖 12-09 21:55 CST「$NEV4 goes live at 2PM UTC on Montra, Elysium. CA drops here and on https://nev4.xyz at launch. Nowhere else.」（https://x.com/nev4_xyz/status/2130662694370116044）。R2711 收录时只有日期（12-09）无钟点，此前从未作为 ≤2h 窗口通知；按 R2708/R2712 先例（官号原帖确认才通知）本轮通知。库内已有卡 nev4，不重复建卡；已在 nev4 卡 schedule 记录官号确认的上线时间。
- 已通知不重复：HOODKIN 21:30（R2708）；Chainbitz ≈21:49（R2709）；KitzyClubz GTD 22:00（R2709）；DRACHENFLUG 22:00（R2709）；RATS 开盘 22:00（R2702）；Hoodwale 23:00（R2712）。
- 窗口内但仅第三方日历（@AZAXYNE / @idirish25），无官号原帖确认 → 不通知：CAPTIVEZ ~15:45 UTC=23:45 CST；Public Facing GTD 16:00 UTC=12-10 00:00 CST。窗口外：$GLASS 12-10 01:00 CST。

## silentAccounts

- ran: true（GIWA，scripts/silent_accounts.py plan --round 2713 → userQuery "GIWA launch"，mentionQuery has:mentions (GIWA OR GIWA_by_Upbit) (mint OR launch) -is:retweet）
- GetXAPI user/search 返回 1 个用户（@VordaLaunch，库内）；mentions 20 帖复用 men_GIWA
- 归一化：userName→username、tweets→data、author.userName→author_username 后 filter：seen 17 / sentToReview 0 / admitted 0 / skipped 17（already_in_library 8、profile_unresolved 9；deferredHandles @GIWA_by_Upbit/@GenLayer/@THZ_GOAT/@Official_Upbit/@WiwaToken 等）

## followGraph

- ran: true（本轮 21:47 CST 实际运行 scripts/follow_graph_scan.py，ok，errors 0，calls 70；上一份快照/结果备份 _r2713_x/fg_snapshot_prev.json、_r2713_x/fg_last_result_prev.json）
- newSmartFollows: 3（@Index_inds 聪明号 Afrectz；@BeinDeFi / @LH_exe 聪明号 paigubobi）；newBigFollowers: 107（去重 94）；admitted: 0

## 软债

- www.canton.network 200；glazecorp.io 429；playground.token.works 200 → lastChecked 2026-12-09 22:02 CST

## 面板

- docsSynced: true（bash scripts/sync_docs_panel.sh，docs round=2713，added=[]）
- meta.round 2713；meta.previousRound 2712；meta.newThisRound=[]；meta.round2713Added=[]；meta.ufCursorR2713 写入；meta.silentNext=DogeEVM；meta.mentionsNext=["DogeEVM","LayerZero","BTC"]；meta.mentionsNextRest=["Elysium"]；nev4 卡 schedule 记录官号确认 22:00 CST

## notify

- notify: true（新的官号确认 ≤2h 窗口 NEV4 22:00 CST；无新收录）
- alert:
```
【早期打新雷达 R2713】
新收录：无。
≤2h 窗口（新，官号确认）：NEV4（@nev4_xyz，库内 nev4，Elysium 生态 / Montra）$NEV4 22:00 CST（14:00 UTC）上线 — 官号原帖 21:55 CST「$NEV4 goes live at 2PM UTC on Montra, Elysium … CA drops here」确认，此前未通知。
已通知不重复：HOODKIN 21:30、Chainbitz ≈21:49、KitzyClubz/DRACHENFLUG/RATS 22:00、Hoodwale 23:00。CAPTIVEZ 23:45 / Public Facing GTD 00:00 仅第三方日历，不通知。
面板：https://reboot7454.github.io/early-scout/
```

## 下一轮轮换

- ufNext: 2696 @elypsisxyz
- mentionsNext: ["DogeEVM","LayerZero","BTC"]；mentionsNextRest: ["Elysium"]
- silentNext: DogeEVM（"DogeEVM"）

- dsNote: 批量筛选与候选复核均为 DeepSeek deepseek-flash：思考开启 finish=length 全 reasoning 无 content → 思考关闭+json_object 得 JSON。dsFallback=false
- discordPeekDeferred: false（只作对照，本轮未读，沿用 R2711/R2712 记录方式）
- pushSha: 2cbeae8（数据 commit；RESULT 内 pushSha 于随后小提交补写）
