# RESULT R2503

- time: 2026-12-05 14:26 CST
- notify: true
- notifyReason: new_admits（veyloramarket）。cashmere-mountain GTD 仍至 18:00 CST，此前已通知，MUST 再读到同一条 03:11 CST「GTD ends and WL FCFS in 15 hours」旧帖且窗未变，不重推；≤2h 再通知窗口约自 16:00 CST 起。Hopburrow 开盘仍为 2026-12-06 00:00 CST，非 ≤2h。universalcapy 官宣 Base Shinobi Keys 仍为 2026-12-06 22:00 CST，非 ≤2h。Satlings 本轮由官网 WL checker 确认 SatSea 白名单免费铸为 2026-12-07 00:00 CST（12-06 16:00 UTC），仍非 ≤2h，单独不通知。
- dsFallback: true
- dsNote: DeepSeek 密钥仍为自 R2394 起无效的同一把（tail e5bb）；本轮未再打密钥。判断/文案本地兜底；未用高成本模型。
- discordPeekDeferred: false（R2502 已于 14:12 CST 做 Discord alpha 补漏并新收 1；本轮为 X 扫描，不立即再 Peek）
- docsSynced: true
- panel: https://reboot7454.github.io/early-scout/
- candidateCount: 5586
- lastFullAfterReset: 2387
- liveFlips: none
- le2hCurrent: cashmere-mountain（GTD 至 2026-12-05 18:00 CST，此前已通知，不重推）
- clearedPrevNewThisRound: wrenagentapp
- newThisRound: veyloramarket
- 未买未签未桥
- pushSha: 68c73374e69adcf7ac2559b3b81c398e572c52e0
- remainingBefore: 423
- remaining: 401
- remainingAfter: 401
- xReads: 20
- xReadsMain: 18
- xReadsSilent: 2
- xReadsProbe: 1
- xReadsExtra: 0
- mode: pace
- softCap: 18
- minSpend: 18
- silentCap: 2
- ufAccountShard: 48
- checkedAt: 2026-12-05 14:26 CST
- resetAtCST: 2026-12-06 08:00 CST
- sharedOccupancyBeforeProbe: 22（R2501 收工 remaining=453，R2502 Discord 核短名单 7 次后约 446，至本轮探测前共享占用约 23，记 22 与探测 423 对齐）
- sharedOccupancyDuring: 2（423−20−2=401）
- 计划来源: python3 scripts/x_budget.py remaining=423（探测 from:squeekchain start 2026-12-04T16:00:00Z，0 命中后 footer 422/1000，故 remainingBefore=423）。mode=pace，不是 post-reset-full（今日重置后首轮全量已是 R2487，lastFullAfterReset 仍为 2387）。
- 主路径 18 次：probe1 + UF2 + must2 + thinWatch4 + thinKW6 + coreKW3。pace 下冻结厚表分片，以保住薄栏 Watch 全读与六条独立 KW；核心栏 KW 本轮跑上轮 X 扫描延后的打新 / Elysium，并轮到挖矿（0 命中仍计）；台子/Meme 与 GO盘核心 KW 以及 mentions 延后至下轮。静号 2 次在 softCap 外，无额外核实读，合计 20。额度够且实际主路径 xReadsMain 等于 minSpend。六条薄栏独立关键词均已跑（DogeEVM、Starknet、核心栏挖矿 KW 0 命中仍计 laneReads=true）。

## 游标
- ufCursor: 2128（下一把 @fomofuzz_lol；本轮原表 2080 @RobinYieldRH 起 unique=48，至 2127 @casebookduel，shardReads=2，wrap=false；uf1 窗内 1 命中、uf2 窗内 20 命中）
- fatCursors: agentPad 743 / bnAgent 175 / elysium 183 / freeMint 444（冻结，kept=0）
- 薄栏 Watch 本轮全读，raw 246 / unique 208，去重后 201 打成 4 条查询（51/50/50/50），skipped 45（already_read 7 + dup 38）

## laneReads（薄栏独立 KW，均已跑）
- LayerZero: true
- Tape/电路: true
- GIWA: true
- DogeEVM: true（0 命中仍计 true）
- BTC: true
- Starknet: true（KW 0 命中仍计 true）

## mentions
- mentionsThis: （本轮 pace 延后）
- mentionsRest: （本轮 pace 延后）
- mentionsNext: LayerZero, BTC, Starknet
- mentionsNextRest: 台子/Meme
- coreKwThis: 打新, Elysium, 挖矿
- coreKwDeferred: 台子/Meme, GO盘

## silentAccounts
- ran: true
- seen: 38
- sentToReview: 0
- admitted: 0
- skipped: 38（too_many_posts 37 + no_product_signal 1 @audraagent）
- deferredHandles: []
- lane: GO盘
- index: 3
- userQuery: "GO launch"（上轮 X 扫描 R2501 跑 index 2 台子/Meme，本轮按连续轮换取 index 3，全栏轮换；不用 Discord R2502 / meta.round=2502 的 index 5 Elysium，也不用 --round 2503 模 11 的 Tape/电路）
- searchUsersFallback: search_posts_all（connectors/x 无 search_users；将 includes.users 转成 search_users 结构后再跑 filter，否则会漏掉作者号）
- 第二枪: 延期队列为空，search_posts_all has:mentions ("GO launch" OR "AR launch") -is:retweet
- 静号路径未改轮次号、未改写历史卡。新收 veyloramarket 来自主路径 Elysium 核心 KW，不是静号路径（该号 103 帖也会过 MAX_POSTS=3 闸门）。

## 新收录
- **Veylora Market @veyloramarket**（id veyloramarket，Elysium 生态）：官网 https://veyloramarket.xyz/ 本轮 HTTPS 200，标题 Veylora Market | OTC Marketplace on Elysium Testnet，简介写 privacy-first OTC marketplace on Elysium Testnet。官号资料栏 t.co 展开即该站。2026-12-05 13:31:15 CST 官帖 https://x.com/veyloramarket/status/2129086174492860916 称测试网可发起密封报价与隐私支付，并已向 @Enter_Elysium 官方生态目录、Hypr Markets 与 @hypurr_co 生态地图提交；Elysium 仍在排队、三处均未上线。2025-09-16 建号，本轮 51 粉 / 103 帖。未见已公布 CA。focus 否。不要与无关医疗站 veylora.io / @veylora 混淆。已进 elysiumWatch 与 userFollowWatch。DeepSeek 密钥无效，判断与文案为本地兜底。

## 已知卡 / 跳过 / 续更
- cashmere-mountain：出售页 mountain.cashmere.exchange 仍 HTTPS 200、标题 Mountain。MUST 再读到同一条 03:11 CST 旧帖，GTD 仍至 12-05 18:00 CST。仍在已通知的开售窗内，不重推；≤2h 再通知窗口约自 16:00 CST 起。
- hopburrow：开盘仍为 2026-12-06 00:00 CST，再读到同一条 12:29 CST 官帖，官网 hopburrow.xyz 仍 HTTPS 200，标题 Hopburrow · Carrot farming on Robinhood Chain。非 ≤2h（≤2h 通知窗约自 22:00 CST 起），不通知。
- universalcapy：开窗仍为 2026-12-06 22:00 CST 在 Base 发放 35 枚 Shinobi Keys，非 ≤2h，不通知。
- satlings：此前把 Sunday 只当成第三方说法。本轮官网 WL checker https://satlings.xyz/check/ HTTPS 200，标题 Satlings — WL Checker，meta 写明「3,333 on SatSea, Sunday 16:00 UTC. Whitelist mint is free; public opens at 6,000 sats。」即官方站点确认 2026-12-06 16:00 UTC = 2026-12-07 00:00 CST。主站 satlings.xyz 仍 200。不是当前 ≤2h（≤2h 通知窗约自 12-06 22:00 CST 起），单独不通知。未再花一次 X 读去展开被截断的官帖全文。
- agenxbnb / TheEyesBTC / agentlabchain / AgentOrbLive / DrDegenDisorder / Montra：已知窗或产品续更，无一 ≤2h。
- ammora（AmmoraHQ）：已在库，测试网/产品续更，无新开窗。
- HonestBullBSC（honestbull，status closed）：社区「mint now open」此前 R2365 已拒，不重开。
- zayrotrade、writ-fi、giwaup、ballast、overdriveagents、undeadordinals、thesatsea、thenativestack、1024hash、citizens-rh、starkchy、bylaw、giwaterminal、nori、wrenagentapp：已在库，本轮不新收。
- @audraagent：今日 13:59 CST 建号、0 粉 / 1 推，自称 Elysium agent-audit，资料无网站，官链是 404 的 X Article，无独立官网与测试网证据。静号闸门 no_product_signal；主路径也过薄不收。
- @xoomecard / @Anome_Official：仅 tapeupio 欢迎帖点名（称 TapeOut 链上游戏在 X Layer），无探索性 X 读、未核独立官网，不收。
- OwlLfg 观察名单 @H00dR00st / @Reind33r1 / @Noodle_Fi：仍仅第三方点名，无探索性读，不收（同 R2501）。
- Universal USDU / LayerZero OFT 新闻不是新早期项目卡。GIWAUP 已在库。
- Canton / Glaze / TokenWorks：本轮刷 lastChecked。canton.network HTTPS 200，标题 Canton Network | The Public Blockchain for Finance；glazecorp.io 仍 429 Vercel Security Checkpoint（同 R2501）；playground.token.works HTTPS 200，标题 Playground · TokenWorks。

## 未收（摘要）
主路径新号仅落地 1（veyloramarket）。@audraagent、@xoomecard、@Anome_Official 及 OwlLfg 点名过薄或仅第三方，不收。静号 38 个未见送审合格项。
