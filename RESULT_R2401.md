# R2401 RESULT

- time: 2026-12-03 16:23:27 CST (Asia/Shanghai)
- repo: Reboot7454/early-scout
- panel: https://reboot7454.github.io/early-scout/
- docsSynced: true
- pushSha: cea2acefe4e65b6b0d56a0cf7ac3babaec7b1def (first main push; this follow-up records sha + forcePanelIds 99901-fun)
- remoteVerified: true（raw.githubusercontent.com/Reboot7454/early-scout/main/docs/data.json 已是 R2401 且含 Hashpad CA；GitHub Pages 核验当时仍缓存 R2400，属部署延迟）
- notify: true
- dsFallback: true
- discordPeekDeferred: true

## 通知理由
既有 Hashpad（@hashpadfun，R2400 收录）首次给出可核验官方平台代币 CA，且平台 Live now 宣布仍在约 17:32 CST 前的开用 ≤2h 窗内。不是新收录。不重推已通知的 Luminary / FARE / Aquilon / SixFamily / SOURCE / Stoq。

## 本轮新收录
无（newThisRound=[]，round2401Added=[]）。

## 既有卡更新
- **hashpad**：官帖 15:32:56 CST 给出 pump.fun CA `6TxSgkRPJ78N76bR5KtKPWqqtMyhUFdqWCqkcbjQpump`（https://x.com/hashpadfun/status/2128392021748678954），币页 https://pump.fun/coin/6TxSgkRPJ78N76bR5KtKPWqqtMyhUFdqWCqkcbjQpump HTTPS 200，标题 Hashpad ($HASHPAD)，回链 @hashpadfun；15:34:45 CST 称 Dex paid。验证口径=官方 X + pump.fun 币页，未走独立 Solana RPC。le2h 仍 true（开用宣布 15:32:15 CST，至约 17:32 CST）。
- **99901-fun**：官帖 15:30 CST（https://x.com/99901dotfun/status/2128391284213899341）与官网 https://99901.fun/（标题 Launch Countdown，datetime=2026-12-03T13:30:00Z）互证，平台币今晚 21:30 CST（13:30 UTC）开盘，0% 平台税。le2h=false，不单开通知。旧档 2026-11-10 21:00 CST 作废。
- **six-family**：15:40:41 CST 跟进帖称将按每链固定 166,666,666.67 解锁其余链。首次开盘已在 R2400 通知，窗已结束（至约 16:01 CST），le2h=false，不重推。
- **luminaries / fare-on-elysium / aquilon**：无新的可核验 CA 或新开盘事实，不重推。写回时 le2h 仍分别为至约 16:43 / 16:29 / 16:57 CST。
- **zero-chain**：public.evm.zero.layerzero.network 仍可达，块高 44913 / 2026-12-03 16:23:13 CST（R2400 为 44846 / 15:45:00 CST），只是出块进度。R2387 已通知可达，不重推。
- Canton / Glaze / TokenWorks 软刷 lastChecked：playground.token.works HTTP 200，canton.network HTTP 200，glazecorp.io HTTP 429。

## X 配额
- remainingBefore: 249
- remaining: 225
- xReads: 24
- xReadsMain: 22
- xReadsSilent: 2
- xReadsProbe: 1（计入 must）
- mode: pace
- softCap: 18
- minSpend: 18
- silentCap: 2（不加进 softCap 加总）
- ufAccountShard: 48
- eveningReserve: 80
- resetAtCST: 2026-12-04 08:00 CST
- 拆分：probe 1 + UF 2 + must 1 + 薄栏 Watch 5 + kwThin 6 + silent 2 + kwCore 3 + mentions 薄栏 3 + mentions 其余 1 = 24
- 主路径 22 略超 softCap 18，为保住薄栏 Watch 全读与六条独立 KW（与 R2400 同口径）。结束后 225，不低于 minSpend。
- R2400 结束后 footer 271，本轮探针前共享占用约 22。

## 游标与分栏
- ufCursor: 459 @Fruits_by_Amy → next 507 @magnitudeagent（kept 48，last=amphoralp，wrap=false，2 次 from: 40+8）
- lastFullAfterReset: 2387（本轮非重置后全量补扫）
- 厚表冻结：agentPad 387，bnAgent 169，elysium 283，freeMint 66
- laneReads：LayerZero=true，Tape/电路=true，GIWA=true，DogeEVM=true，BTC=true，Starknet=true，打新=true，挖矿=false，台子/Meme=false，GO盘=true，Elysium=true
- 核心 KW 本轮：GO盘、Elysium、打新；挖矿与台子/Meme 核心 KW 未跑（挖矿走了 mentions 其余）
- mentions 薄栏：DogeEVM / Starknet / LayerZero
- mentions 其余：挖矿（0 帖）
- mentionsNext：Tape / GIWA / BTC

## silentAccounts
- ran: true
- seen: 49
- sentToReview: 0
- admitted: 0
- skipped: 49
- deferredHandles: []（filter 曾列出 elonmusk/NASA 等提及噪声，不是静号发射账户，不携带）
- skipReasons: too_many_posts=30，profile_unresolved=10，deferred_overflow=9
- lane: GO盘（2401%11=3）
- userQuery: "GO launch"（噪声大，含 K-pop 等）
- reads: 2
- 无 search_users：第一枪用 searchPostsAll 作者替代；队列空，第二枪搜别人帖子里的 @，未翻页
- butterflysolely 为 Montra 助推号（22 帖>MAX_POSTS=3），不收录

## 其它
- dsFallback: true。DeepSeek HTTP 401 invalid api key（tail e5bb，与 R2394–R2400 同一把），本地判断/文案，未换高成本模型。
- discordPeekDeferred: true。本 runner 无浏览器登录 Discord，沿用延期，不催登录。
- 未买、未签、未桥、未提交交易。
