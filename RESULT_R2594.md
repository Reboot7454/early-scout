# RESULT R2594

- round: 2594
- time: 2026-12-07 14:47 CST (Asia/Shanghai)
- mode: pace
- remainingBefore: 297
- remaining: 268
- xReads: 29
- xReadsMain: 26
- xReadsSilent: 2
- xReadsProbe: 1
- xReadsExtra: 0
- softCap: 18
- minSpend: 18
- silentCap: 2
- ufCursor: 1161 @digent_coin
- ufShard: 1112 @FULCRUM_elysium → 1160（unique=48，wrap=false；NF=1 @Haltercard idx 1139；下一 cursor 1161 @digent_coin）
- fatCursors: agentPad 772 @wagmint_bnb / bnAgent 154 @Mastereeoz / elysium 79 @AkropolisEly / freeMint 268 @modelcitizensgg
- mentionsThis: []（overflow 延期）
- mentionsNext: Tape/电路, GIWA, DogeEVM
- mentionsNextRest: 打新
- coreKwThis: 打新, 台子/Meme, GO盘
- coreKwDeferred: [挖矿, Elysium]
- docsSynced: true
- dsFallback: true
- dsOk: false
- dsNote: DeepSeek 密钥仍为自 R2394 起无效的同一把；本轮未再打密钥以免重复 401。判断、评分与文案为本地兜底，未改用高成本模型。
- dsReason: DeepSeek key invalid since R2394; local admit/copy, no high-cost model
- discordPeekDeferred: true
- notify: true
- notifyReason: 本轮新收录 DeWEB Launchpad（@DeWEBLaunchpad）。无首次进入的 mint/开盘 ≤2h 窗。Quantum Punks 白名单铸仍约今日 20:00 CST（核验时约 5.21 小时），尚未 ≤2h，不提前通知。
- newThisRound: [deweb-launchpad]
- le2h: []
- firstTimeLe2h: []
- openedThisRound: []
- soldOutThisRound: []
- candidateCount: 5657
- tenLanes: 打新｜挖矿｜台子/Meme｜GO盘｜LayerZero｜Elysium生态｜Tape/电路｜GIWA｜DogeEVM plus BTC/Starknet
- pushSha: cab9fa9b4bfc41101ef748d15a46d9c18a798d78
- focusBanRespected: true
- fatFrozen: false

## laneReads
- userFollowWatch shard: ran（2 reads；1112 @FULCRUM_elysium 起，NF=1 @Haltercard，取 48 unique，cursor 前进至 1161 @digent_coin，wrap=false）
- must/≤2h: ran（3 reads；在既有必盯之外补入 @hermesliquid / @NovaStarknetBot，must 扩成 3 批，已计入 overflow，未另开探索性读）
- thinWatch: ran（8 batches；qlen≤512 无法压进更少批次，全读优先于 softCap）
- thinKW LayerZero: ran
- thinKW Tape/电路: ran
- thinKW GIWA: ran
- thinKW DogeEVM: ran
- thinKW BTC: ran
- thinKW Starknet: ran
- fat agentPad: ran（747 @garuda_markets → next 772 @wagmint_bnb，n=25，1 read，wrap=false）
- fat bnAgent: ran（115 @Handln → next 154 @Mastereeoz，n=25，1 read，wrap=false）
- fat elysium: ran（49 @Elysight → next 79 @AkropolisEly，n=26，1 read，wrap=false）
- fat freeMint: ran（238 @NinefoldArt → next 268 @modelcitizensgg，n=25，1 read，wrap=false）
- coreKW 打新: ran
- coreKW 台子/Meme: ran（补上轮延期）
- coreKW GO盘: ran（补上轮延期）
- coreKW 挖矿: deferred（pace 仅 3 条核心栏，已含打新与补扫 台子/Meme、GO盘）
- coreKW Elysium: deferred
- mentionsThin Tape/电路: deferred（overflow）
- mentionsThin GIWA: deferred（overflow）
- mentionsThin DogeEVM: deferred（overflow）
- mentionsRest 打新: deferred（overflow）

## silentAccounts
- ran: true
- seen: 33
- sentToReview: 0
- admitted: 0
- skipped: 33
- deferredHandles: []
- skipReasons: {too_many_posts: 28, already_in_library: 4, suspended: 1}
- lane: BTC
- index: 9
- userQuery: Ordinals mint
- reads: 2
- searchUsersFallback: search_posts_all
- secondGun: get_users_by_usernames（解析上一轮队列 @dogstarter，未翻页）
- alreadyInLibrary: [TheEyesBTC, satoswapapp, pqsbcats, Quantum_insc]
- secondGunResult: {dogstarter: suspended}
- note: index=9 BTC，userQuery「Ordinals mint」，全栏轮换未锁在 Elysium/BNB/Robinhood。search_users 不可用，第一枪 fallback 为 search_posts_all「Ordinals mint」。第二枪 get_users_by_usernames 返回 User has been suspended: [dogstarter]；filter 曾记 profile_unresolved，本轮改记 suspended 并清空 deferredHandles，不再排队、不探索性补读。filter seen=33、sentToReview=0、admitted=0、skipped=33。未见需送审的 0 帖壳号。payload 在 /tmp 与 _r2594_x，未提交。未改轮次号逻辑、未改写历史卡正文。

## 新收录
- deweb-launchpad / DeWEB Launchpad（@DeWEBLaunchpad）：今日 14:29 CST 首帖 https://x.com/DeWEBLaunchpad/status/2129825631647219739 宣布在 @XLayerOfficial 免费上链建站发射台已开，自称每笔发射由 @TapeOutWorld 电路链上校验。官号 2026-05-15 13:27 CST 开号，本轮 0 粉 / 1 帖。官网 https://10-2-101.tapekit.org/launchpad/ 独立核验 HTTPS 200、标题 tape://，但返回的是 Tape 网关通用 Service Worker 引导页，发射台界面未独立读到，静态页无 x.com 回链（siteXMutual=false）。已同时写入 tapeWatch、tapeOutWatch 与 userFollowWatch。普通新卡 focus=false，不标 Elysium。DeepSeek 无效，本地兜底。

## 明确跳过
- HonestBull：本轮未见 @HonestBullBSC 新官帖。官网 honestbull.xyz 仍 HTTPS 200，首页现强调早期建设者 NFT/空投登记「即将开启」，并仍有「进入铸造」入口。不把站点改版或第三方传言当作重新开铸，保持 closed，不重推、不探索性补读官号。
- @repochain：GO盘栏仅第三方提及，不探索性补读，不收录。
- GO盘关键词大量 SaaS/视频/AWS/UPI 等噪声，以及已有项目讨论，不足以作为早期官方新卡。
- @ElysioBot：Elysio 官帖给出的从 X 发射机器人，已作为 elysio 卡链接补上，不另建新卡。
- 静号路径 33 个均为 too_many_posts / already_in_library / suspended，0 送审。@dogstarter 已确认 suspended。

## 库内刷新（不重推，除非另标）
- Quantum Punks：本轮未见新官帖。官网 quantumpunks.fun 仍 HTTPS 200，页上仍见 Not started，并写 whitelist applications are closed；WL 今日 20:00 CST / 公售 21:00 CST（核验时距 WL 约 5.21 小时），尚未 ≤2h，不提前通知。
- Quantum Layer：本轮仍未见新的收官或延期官帖。按 R2589 的 11:24 CST 官帖+2h 估关闭约 13:24 CST，该估时窗已过。同一收官窗已在 R2589 通知，不重推，也不在无官帖/无页面证据时改标售罄。
- Satlings：14:08 CST 官帖称 diamond hands 已在 satsea 上线（封印 satling 获收藏荣誉，早鸟至 12 月 13 日 +25%）；14:20 CST 回复澄清该加成是荣誉分，而非 $SATLINGS 本身。这是售罄后的产品功能，不是新铸窗。官网 satlings.xyz 仍 HTTPS 200。开售/售罄已分别在 R2586 / R2590 通知，不重推。
- vee2：14:10 CST 续报 $VEE2 回购销毁（本笔 856,031，累计 31,191,147，约 3.12% 供给）；14:28 CST 转发自己较早的 Stock pairs are live 帖。官网 vee2.fun 本轮仍 SSL UNEXPECTED_EOF。不是新的首次开盘窗，不重推。
- elysio：14:10–14:40 CST 多条官帖继续讲 PQ/TLS、Launch studio 一次审批，并给出从 X 发到 Elysium 的步骤（向 @ElysioBot 发帖）。官网 www.elysio.io 本轮 HTTPS 200。这是产品说明，不是 mint/开盘窗，不重推。
- COIN-OP（@coinop_tape）：14:14–14:17 CST 称 Tournament #3 已在 X Layer BIT RAIN 开赛，报名截止今日 14:00 UTC（22:00 CST）。这是已上线街机的杯赛截止，不是主网免费 mint/开盘窗，不按开铸通知。
- Quadrix：14:40 CST 官帖预告周二 14:00 KST（12-08 13:00 CST）GIWA Sepolia 上 10 个测试网金库迁址。属测试网产品迁移，不是主网铸窗，不重推。
- LatchedPad：14:02 CST 那条 roadmap 已在 R2593 记录，本轮只刷 lastChecked。
- theeyesbtc：14:11 / 14:25 CST 为引用与互动回复，未见新的官方开铸钟点。开铸仍为 2026-12-08、无精确时钟。官网 eyes4384.com 本轮仍 SSL UNEXPECTED_EOF。不是 ≤2h，不重推。
- TapeFomo / TAPEMONKEY / OKBLatch / CHOK / AntNestWars / LingxiPet / NORIGIWA / quantumsafe_ / STARKPad：均为产品叙事、黑客松报名或互动回复，不是新的首次铸造/开盘窗，不重推。
- Canton / Glaze / TokenWorks：canton.network 200；glaze.network 仍为 Stan 待售页；glazecorp.io 429；playground.token.works 200。只刷 lastChecked。

## xQuota 说明
R2594 为重置后本配额日后续轮（R2583 已做 post-reset-full，勿再全量补扫），mode=pace。
探针 earlyscoutquota_r2594 已预先消耗 1 读，remainingAfterProbe=296，remainingBefore=297。
主路径 26 次（UF2+must3+thinWatch8+fat4+kwThin6+kwCore3）；thinWatch 因 qlen≤512 需 8 批全读，must 因补入 hermesliquid/NovaStarknetBot 扩成 3 批，因而主路径超过 pace softCap 18。按 overflow 规则裁掉 mentionsRest 与 mentionsThin，未砍栏、未砍打新、未砍六条薄栏 KW、未砍 UF。核心栏含打新，并补上轮延期的 台子/Meme 与 GO盘；挖矿 与 Elysium 核心栏本轮延期。静号 2 次在 softCap 之外。无额外核验读。收工 remaining 268/1000（本轮主动 1+26+2=29，算术 297-29=268，跑中无额外共享占用）。

## alert
【早期打新雷达 R2594】
新收录 DeWEB Launchpad（@DeWEBLaunchpad）：今日 14:29 CST 首帖宣布在 X Layer 免费上链建站发射台已开（https://10-2-101.tapekit.org/launchpad/），0 粉、仅 1 帖，属 TapeOut / DeWEB；独立核验该 URL 为 HTTPS 200，但返回的是 tape:// 网关引导页，发射台界面未独立读到。
Quantum Punks（@quantum_punks）白名单铸仍约今日 20:00 CST（核验时约 5.21 小时），尚未 ≤2h。
面板：https://reboot7454.github.io/early-scout/
