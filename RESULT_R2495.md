# RESULT R2495

- time: 2026-12-05 11:29 CST（Asia/Shanghai）
- notify: true
- notifyReason: new_admits（sodastack, qntmdex, lethe-ely, thirium）
- dsFallback: true
- dsNote: DeepSeek HTTP 401 Authentication Fails, invalid api key (tail e5bb)；本轮未再打密钥，沿用同日 R2492/R2493 探测仍 401（request_id 1466cc47-30c7-479b-8fdf-420992dd3ff2）；判断/文案本地兜底；未用高成本模型；密钥自 R2394 起无效
- discordPeekDeferred: false（R2494 已于 11:12 CST 做 Discord Peek；本轮为 X 扫描，不立即补 Peek）
- docsSynced: true
- panel: https://reboot7454.github.io/early-scout/
- candidateCount: 5579
- lastFullAfterReset: 2387
- liveFlips: none
- le2hCurrent: cashmere-mountain（GTD 至 2026-12-05 18:00 CST，此前已通知，本轮 MUST 再读到同一出售窗且页仍 200，不重推；≤2h 再通知窗口约自 16:00 CST 起）
- 未买未签未桥

## X 配额
- remainingBefore: 688
- remaining: 655
- remainingAfter: 655
- xReads: 31
- xReadsMain: 28
- xReadsSilent: 2
- xReadsProbe: 1
- xReadsExtra: 1（get_users_by_usernames sodastack,qntmdex,lethe_ely,spinor_,useautonomo,thiriumhq，核实新号，不占砍栏）
- mode: ample
- softCap: 28
- minSpend: 20
- silentCap: 2
- ufAccountShard: 50
- checkedAt: 2026-12-05 11:21 CST
- resetAtCST: 2026-12-06 08:00 CST
- sharedOccupancyBeforeProbe: 24（R2493 收工 remaining=712，至本轮探测前共享占用约 24，含 R2494 的 1 次 X 资料读取）
- sharedOccupancyDuring: 2（688−31−2=655）
- 计划来源: python3 scripts/x_budget.py remaining=688（探测 from:squeekchain 0 命中后 remaining=687，故 remainingBefore=688）。mode=ample，不是 post-reset-full（今日重置后首轮全量已是 R2487，lastFullAfterReset 仍为 2387）。
- 主路径 28 次：probe1 + UF2 + must2 + fat4 + thinWatch4 + thinKW6 + coreKW5 + thinMen3 + restMen1。静号 2 次在 softCap 外，另额外 1 次核实新号，合计 31。额度够且实际 xReads 未远低于 minSpend。六条薄栏独立关键词均已跑（DogeEVM、Starknet KW 0 命中仍计 laneReads=true；核心栏挖矿 0 命中）。

## 游标
- ufCursor: 1886（下一把 @justheadzhq；本轮原表 1836 @elysiumfamily_–1885 @chaoticordernft，unique=50，shardReads=2，wrap=false，nf=0）
- fatCursors: agentPad 702 / bnAgent 115 / elysium 142 / freeMint 404
- 本轮 fat 分片：agentPad 662→702（m3m3agent–fieldsdottrade，skipped 0）；bnAgent 74→115（proxisfun–pheromonexyz，skipped 1）；elysium 102→142（nodalbuildapp–quoted_xyz，skipped 0）；freeMint 364→404（baggieshood–tinylegends_io，skipped 0）
- 薄栏 Watch 本轮全读，203 个新 handle 打成 4 条查询（约 51/51/51/50，避免默认 6 批撑破 softCap）

## laneReads（薄栏独立 KW，均已跑）
- LayerZero: true
- Tape/电路: true
- GIWA: true
- DogeEVM: true（0 命中仍计 true）
- BTC: true
- Starknet: true（KW 0 命中仍计 true）

## mentions
- mentionsThis: LayerZero, BTC, Starknet
- mentionsRest: 挖矿
- mentionsNext: Tape/电路, GIWA, DogeEVM

## silentAccounts
- ran: true
- seen: 43
- sentToReview: 1
- admitted: 1（sodastack）
- skipped: 42（filter 在 data.json 已写入后跑，把 sodastack / QntmDex / Lethe_Ely / thiriumHQ 记成 already_in_library；按收录前重建：sentToReview=1 为静号官号 @sodastack。官方 filter 其余 skipReasons：already_in_library 6 + posts_unknown 2（spinor_ / useautonomo，资料已人工看过未收录）+ too_many_posts 34）
- deferredHandles: []
- lane: BTC
- index: 9
- userQuery: "Ordinals mint"（2495%11=9，全栏轮换，不是只搜 Elysium/BNB/Robinhood）
- searchUsersFallback: search_posts_all（connectors/x 无 search_users）
- 第二枪: 延期队列为空，search_posts_all has:mentions (Ordinals OR CRC20 OR ShieldedNaka) (mint OR launch) -is:retweet
- 静号路径未改轮次号、未改写历史卡。qntmdex / lethe-ely / thirium 走主路径收录，不计入静号 admitted

## 新收录
- sodastack（Soda / @sodastack / 打新）
  - Bitcoin Ordinals 1/1；官号 2026-03-02 04:55 CST 开号，本轮 751 粉 / 0 帖，xUserId 2028212433584787456
  - 官网 https://soda.delivery/ 200，标题 SODA；铸造时间仅见第三方（如 https://x.com/Sohrab5954/status/2128927791382933703，称 10k 1/1，@itsdonnyok）
  - 0 帖但站点已确认存活，故不标 shell_deferred；经静号 BTC「Ordinals mint」路径收录
  - focus=false；已写入 userFollowWatch 与 btcPrivacyWatch；不是当前 ≤2h
- qntmdex（Qntm Dex / @QntmDex / Elysium）
  - 官号 2026-12-03 19:03 CST 开号，本轮 137 粉 / 64 帖，xUserId 2128444674017005568
  - 官网 https://qntmdex.fun/ 200，“Quantum DEX — Post-Quantum WOTS+ RFQ DEX on Elysium”；CA 0x0c2e2b03d94958b5ae7e5aa25e6aff4dece9be54（$QNTM，caUnverified=true）
  - 置顶 https://x.com/QntmDex/status/2128465944645415387（2026-12-03 20:26 CST）；经 @DrDegenDisorder 祝贺帖见到
  - focus=false；已写入 userFollowWatch 与 elysiumWatch；状态 live；不是当前 ≤2h
- lethe-ely（Lethe Wallet / @Lethe_Ely / Elysium）
  - 官号 2026-11-18 07:35 CST 开号，本轮 88 粉 / 36 帖，xUserId 2122835473215430656
  - 官网 https://www.letheprivacy.xyz/ 200，“Lethe · Private money on Elysium”；CA 0x4DC6Fb57Cd7AF23D928B2Ab29BD4f43B300ea402（caUnverified）
  - 置顶 https://x.com/Lethe_Ely/status/2128958526873805083（2026-12-05 05:04 CST）称 Lethe Wallet is live
  - 与库内已有卡 lethe / @lethefund / https://lethe.fund/（仍 200，Swap/Perps）同名，未证实同一团队，故另开新卡、不合并
  - focus=false；已写入 userFollowWatch 与 elysiumWatch；状态 live；不是当前 ≤2h
- thirium（Thirium / @thiriumHQ / 台子/Meme）
  - 官号 2026-12-05 00:44 CST 开号，本轮 2 粉 / 29 帖，xUserId 2128892373992120320
  - 官网 https://thirium.com/ 200，“Thirium | Solana Trading Terminal”，beta 邮箱候补；置顶 https://x.com/thiriumHQ/status/2129011908103573762（2026-12-05 08:36 CST）
  - 未见代币/铸造
  - focus=false；已写入 userFollowWatch；状态 watching；不是当前 ≤2h

## 未收录
- spinor_：个人号（8990 粉），简介仅 @montraXYZ|@cashcat_token，未作项目卡
- useautonomo：x402 台子已于 12-01 起上线并有 $AUTONOMO 回购，偏晚；autonomo.fun 200；useautonomo.com 跳到无关 B2B
- scrochrh：R2493 已拒（免费铸造已关）
- honestbull：库内 @HonestBullBSC 卡自 R1921 已关闭；本轮「mint now open」转帖为过时信息

## 已知卡更新（不重推）
- cashmere-mountain：仍 le2h=true，GTD 至 2026-12-05 18:00 CST，不重推
- theeyesbtc：铸造 12-08 / WL 12-07
- agenx：铸造 2026-12-07 00:00 CST，合约已在 R2492 写入
- agentorb-live：09:18 CST「open this hour」窗口已过，仍为按小时的 Agent-ID 窗口，不是新的 ≤2h
- agentlabchain：上线 12-10
- pixel-puffins：铸造 12-06
- kitzyclubz：铸造 12-09
- degen-disorder：车门 2026-12-06 06:10 CST，39/40 座（本轮未重抓站点，沿用 R2493 检查）
- unseen-ordo：Phase II 空投帖，不是新铸造
- heliosliq：Epoch 1 至 12-06
- ordvibe：刷新 lastChecked
- Canton 站点 canton.network 仍 200；glazecorp.io 仍 429；glaze.network 仍为出售页；TokenWorks 只刷 lastChecked（11:27 CST）

## 推送
- docsSynced: true
- pushSha: pending
