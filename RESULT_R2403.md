# R2403 RESULT

- time: 2026-12-03 17:32 CST (Asia/Shanghai)
- round: 2403
- workdir: /workspace/early-scout/
- panel: https://reboot7454.github.io/early-scout/
- docsSynced: true
- notify: false
- notifyReason: 本轮无新收录；Hashpad 开用 ≤2h 窗在写回时结束（约 17:32 CST），CA 已在 R2401 通知，不重推；99901 仍今晚 21:30 CST，尚未进入 ≤2h。OffRail 上线、Zeroport 风险提示、Globe 自称 live 均为已在库项目更新。
- dsFallback: true（DeepSeek HTTP 401 invalid api key tail e5bb，同 R2394–R2402；本地收录/文案，未升昂贵模型）
- discordPeekDeferred: true（本 runner 无浏览器登录 Discord，沿用延期，不催登录）
- lastFullAfterReset: 2387（本轮非重置后全量补扫）
- fatCursors frozen: agentPad 387 / bnAgent 169 / elysium 283 / freeMint 66

## X quota
- remainingBefore: 143
- remaining: 128
- xReads: 15（主路径 15 + 静号 0；探针 1 计入 must）
- xReadsMain: 15
- xReadsSilent: 0
- xReadsProbe: 1
- mode: tight
- softCap: 10
- minSpend: 10
- silentCap: 1（不计进 softCap 加总）
- ufAccountShard: 40
- eveningReserve: 80
- resetAtCST: 2026-12-04 08:00 CST
- note: 开跑前共享占用约 35（R2402 结束 178→探针前 143）。本轮略超 softCap 以保住薄栏 Watch 全读与六条独立 KW。结束后 remaining=128（相对算术 143-15=128，中途无额外共享占用）。

## UF cursor
- start: 555 @nomadfinanceio
- kept: 40（@nomadfinanceio → @Villagers_RH）
- next: 595 @ApogeeAiFun
- wrap: false
- shardReads: 1
- ufCursor: 595

## laneReads
- 薄栏独立 KW：LayerZero=true, Tape/电路=true, GIWA=true, DogeEVM=true, BTC=true, Starknet=true
- 核心栏：打新=false, 挖矿=false, 台子/Meme=false, GO盘=false, Elysium=false（tight 预算顺延）
- mentionsThis: DogeEVM / Starknet
- mentionsRest: none
- mentionsNext: LayerZero / Tape / GIWA

## silentAccounts
- ran: false
- seen: 0
- sentToReview: 0
- admitted: 0
- skipped: 0
- deferredHandles: []
- skipReasons: 本连接器无 search_users（GET /2/users/search）；silentCap=1 但无法按 plan 调用，未用推文搜索或砍栏替代
- lane: Elysium（2403%11=5）
- userQuery: Elysium mint
- 静号路径不改轮次号、不改写历史卡

## newThisRound
- （无）

## updates (not re-notify)
- hashpad：无新官帖，开用 ≤2h 至约 17:32 CST，写回时窗已结束；CA 已在 R2401 通知，不重推
- 99901-fun：官网倒计时仍 datetime=2026-12-03T13:30:00Z（今晚 21:30 CST），尚未进入 ≤2h
- offrail：官帖 11:27 CST 称 launch day 已上线并烧掉首笔 $OFR，官网 200；已在库（R901），开盘已过 ≤2h，不重推
- zeroportlaunch：17:10 CST 社区公告，建议在官方公共访问就绪前不要桥接/买币/连钱包；风险提示，不是开盘
- globemkts：自称 ATLAS Day 1 已 live / fully operational；不是新的 mint 窗，ATLAS 可达已在 R2387 通知
- dex-protocol：GIWA Sepolia 交易仍 Coming soon
- six-family / shock-cat / unswappable / alephtape / chimi-giwa / luminaries / fare-on-elysium / aquilon：无应重推新事实
- zero-chain：RPC 仍可达，块高 45058 / 2026-12-03 17:28:19 CST（进度，R2387 已通知可达）
- Canton launch.supanova.app 200、TokenWorks playground 200、Glaze 429，只刷 lastChecked

## push
- pushSha: ce03948794c4da61865a0fe4a57610dc418a581b
