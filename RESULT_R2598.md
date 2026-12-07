# RESULT R2598

- round: 2598
- at: 2026-12-07 17:07 CST (Asia/Shanghai)
- notify: true
- notifyReason: 本轮新收录 hatchpad。BIBIAI 15:44 CST 已通知的公平铸造仍在窗口内（开窗约 83 分钟），不重推。Quantum Punks（@quantum_punks）白名单铸仍约今日 20:00 CST（核验时约 2.88 小时），尚未 ≤2h，不提前通知。
- docsSynced: true
- dsFallback: true
- dsOk: false
- dsNote: DeepSeek 密钥仍为自 R2394 起无效的同一把；本轮未再打密钥以免重复 401。判断、评分与文案为本地兜底，未改用高成本模型。
- discordPeekDeferred: true
- newThisRound: [hatchpad]
- le2h: [bibi-ai]
- firstTimeLe2h: []
- candidateCount: 5660
- officialAutoBuy: N/A

## X quota / pacing
- remainingBefore: 71
- remainingAfterProbe: 70
- remaining: 47（跑中最后可见额度脚注；算术 71-20=51，跑中另有共享占用）
- xReads: 20（probe 1 + main 18 + silent 1）
- mode: tight
- softCap: 10
- minSpend: 10
- silentCap: 1（不计 softCap）
- ufAccountShard: 40
- startTime: 2026-12-07T06:00:00Z
- lastFullAfterReset: 2583（本轮不是重置后全量补扫）
- note: 开跑 live 探针显示 remainingBefore=71，共享占用已把 R2597 账面 98 降到 71，故 tight（eveningReserve=80，remaining≥50）。主路径 18 次因 thinWatch 4 批（QLEN 1024）+ must 2 批超过 softCap 10；overflow 只裁 mentionsThin / mentionsRest，未砍 UF、未砍六条薄栏 KW、未砍打新（本轮唯一 kwCore 名额花在打新上）。核心栏延期：挖矿、台子/Meme、GO盘、Elysium。静号 1 次在 softCap 之外，第二枪未打。无额外核验读。

## laneReads
- LayerZero: true
- Tape/电路: true
- GIWA: true
- DogeEVM: true
- BTC: true
- Starknet: true
- kwCore打新: true
- kwCore 挖矿: false（本轮延期）
- kwCore Elysium: false（本轮延期）
- kwCore 台子/Meme: false（本轮延期）
- kwCore GO盘: false（本轮延期）
- mentionsThin Tape/电路, GIWA, DogeEVM: false（overflow 延期，mentionsNext 仍为这三栏）
- mentionsRest 打新: false（overflow，mentionsNextRest 打新）

## cursors
- ufCursor: 1329 @oxano_io（本轮 1289 @usehedgefun 起，n=40，wrap=false，nf=0）
- fatCursors: agentPad 870 @CrawlersAgent；bnAgent 273 @baseddenim402；elysium 182 @usecarryfield；freeMint 370 @hokiseries

## silentAccounts
- ran: true
- seen: 56
- sentToReview: 1
- admitted: 1
- skipped: 55
- admittedIds: [hatchpad]
- lane: 台子/Meme
- index: 2
- userQuery: launchpad
- reads: 1
- searchUsersFallback: search_posts_all
- secondGun: false（silentCap=1）
- skipReasons: too_many_posts 23, already_in_library 6, profile_unresolved 10, deferred_overflow 16, no_product_signal 1（后由站点核验覆盖为送审）
- deferredHandles: 结转 R2595–R2597 的 10 个（Starknet, starkpad, Raydium, Pumpfun, solarkdotfun, StarkWareLtd, circuitxtrade, Whiskrchain, GraffitiBLKCHN, magicking_），供 silentCap≥2 时一次批量解析。
- 全栏轮换未锁在 Elysium/BNB/Robinhood。search_users 不可用，第一枪 fallback 为 search_posts_all「launchpad」（start 2026-12-06T09:00:00Z，max_results=25，未翻页）。filter 初判 @4chanonchain 为 no_product_signal（3 帖 / 31 粉，资料栏无网站）；独立打开官帖与 hatchpad.pages.dev 后确认是 Solana pump.fun 发币前端，改送审并收录。payload 在 /tmp 与 _r2598_x，未提交。

## admits / updates
- 新收录 hatchpad（HATCHPAD / @4chanonchain）：开号于 2026-12-06 20:35:28 CST，本轮约 31 粉 / 3 帖。17:02 CST 官帖宣布 Solana 上的 pump.fun 发币前端。官网 https://hatchpad.pages.dev/ HTTPS 200，标题 HATCHPAD；/api/coins 返回空列表。页内写明 20% 创作者 / 80% 金库手续费，金库 D4aMDEeNeiLvBL59MqxojZvUXd5cDpLJF2Tmc6WiTsX，并声明不隶属 pump.fun。自定义域名 hatchpad.fun 本轮 Cloudflare 525（SSL handshake failed）。站点未见回链推特（siteXMutual=no）。不是免费 mint，focus=false。已加入 userFollowWatch 与 flapPadWatch。DeepSeek 密钥无效，判断与文案为本地兜底。
- 刷新 bibi-ai：官帖仍为今日 15:44 CST 已通知的「FAIR MINT IS NOW LIVE」；官网 bibiai.meme 仍 HTTPS 200，页上写「铸造已开启」。核验时距开窗约 83 分钟，窗口仍 ≤2h，但不重推。
- 刷新 quantum-punks：本轮未见新官帖。官网 quantumpunks.fun 仍 HTTPS 200，标题 Quantum Punks · Bitcoin Ordinals。白名单铸仍今日 20:00 CST、公售 21:00 CST（核验时距 WL 约 2.88 小时），尚未 ≤2h，不提前通知。
- 轻刷 lastChecked：kitzyclubz（kitzyclubz.xyz 仍 200，免费铸造仍 12 月 9 日，不重推）、runin-ai（已知每日 20:00 CST $RMINE 窗；官网 runinai.com 本轮 TLS 握手失败 curl rc 35，未改判下线，不重推）、ktiger-horang（15:49 CST 再申公平发射、尚无 CA，不重推）、void-giwa（官网 LIVE 已在 R2595/R2596 记录，不重推）、starkpad-fun（TEK 专区称第一个将在几天内上线，无精确钟点，不重推）、vee2（17:00 CST 盘点四链曲线已 LIVE，属已上线续报，不重推）、nova-starknet（16:41 CST 限价单上线，功能更新，不重推）、ordvibe（12 月 15 日两扇免费铸造窗，不是当前 ≤2h，不重推）、qwoop（主网两天数据续报，不重推）。Canton/Glaze/TokenWorks 刷 lastChecked；playground.token.works 本轮 HTTPS 200。
- 跳过 Danims Launchpad（@STEVENSyetjf）：上轮已跳过的个人 GitHub Pages 测试网发射台（GIWA Sepolia / Ammora SDK），仍无独立项目官号，不收录。
- 跳过 @Sowalletapp：2026-08-24 开号、不够极早期的预市场钱包平台，不收录。

## push
- pushSha: c1aec65b4c21194487624f01f92aabe8aec81d8d
- dataCommit: c1aec65 R2598: admit HATCHPAD, watchlist refresh
- remote: origin/main 已推送 (83c648a..c1aec65)
- 面板：https://reboot7454.github.io/early-scout/
