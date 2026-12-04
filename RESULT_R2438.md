# 早期打新雷达 R2438 RESULT

- time: 2026-12-04 13:53:24 CST（Asia/Shanghai）
- notify: true
- docsSynced: true
- dsFallback: true（DeepSeek HTTP 401，api key invalid 尾 e5bb；本地兜底文案，未改用高成本模型）
- discordPeekDeferred: true
- newThisRound: qsphinx
- le2hCurrent: （空；cashmere-mountain GTD 18:00 CST 尚未进入 ≤2h；keystrokenft 开铸 22:00 CST 不是 ≤2h；czcatz Flap 20:00 CST 不是 ≤2h；kitzyclubz playtest 快照 22:00 CST 不是铸造钟点；ordvibe 2026-12-05 04:25 CST 不是 ≤2h）
- xReads: 24
- xReadsMain: 22
- xReadsSilent: 2
- xReadsProbe: 1
- remainingBefore: 472
- remaining / remainingAfter: 444
- mode: pace
- softCap: 18
- minSpend: 18
- silentCap: 2
- ufCursor: 1201（本轮 1153 @0xaxmsmart 起，已知 NF 未读 0，kept 48 @0xaxmsmart–@Agentlifebnb，next @agent_kabosu，wrap=false）
- fatCursors: agentPad 471 / bnAgent 253 / elysium 367 / freeMint 150（本轮 pace，厚表冻结未刷）
- fatCursorsFrozen: true
- laneReads: layerZero=true tape=true giwa=true dogeEvm=true btc=true starknet=true
- silentAccounts: ran=true seen=10 sentToReview=0 admitted=0 skipped=10 deferredHandles=（空）lane=GIWA index=7 userQuery="GIWA launch"
- lastFullAfterReset: 2387（本轮不是重置后首轮全量补扫）
- pushSha: 31811ac8ed36bd84d223837196f1f9dac16b1756

## 新收录
1. **qsphinx** @qsphinx_ — https://qsphinx.si/ — 台子/Meme。官网 HTTPS 200，标题 QSPHINX · The Crypt，og 写 QSPHINX · the sealed-coin launchpad，描述称 Zcash bunker、quantum seals，页面脚本 `const X_HANDLE = 'qsphinx_'` 回链官推。自称在 pump.fun 上发射带 ZEC bunker / SPHINCS+ 封印的币，站点写 live · mainnet CA pending，本轮未见已核验 CA。官网未写 Elysium，不进该栏。官帖 https://x.com/qsphinx_/status/2128725988934840686 于 2026-12-04 13:40:00 CST。账号 2026-10-09 22:10:42 CST 开号，245 粉 / 54 帖。不是 ≤2h。

## 重要更新
- **keystrokenft** 官号再确认 Snapshot 08:00 UTC / Mint 14:00 UTC（16:00 / 22:00 CST），不是 ≤2h，不重推。
- **kitzyclubz** 官号再确认 playtest 快照于 4 Dec 14:00 UTC（22:00 CST）取 top 300 GTD；铸造钟点仍未官宣，不按 ≤2h，不重推。
- **ordvibe** 官号转帖再确认档期为 Dec 4 12:25 PM PST（2026-12-05 04:25 CST），不是 ≤2h，不重推。
- **cashmere-mountain** GTD 仍为 2026-12-04 18:00 CST，本窗无新官帖，尚未进入 ≤2h（约 16:00 CST 起算），不重推。
- **czcatz** 档期仍为 2026-12-04 20:00 CST（12:00 UTC）Flap，本窗无新官帖，不是 ≤2h，不重推。
- **eelpeg** 官号 07:59 CST 称 First token on launchpad is live now；11:50 CST Alchemy 资助帖 R2437 已记。不是新的全面开放钟点。R2435 已通知新收录，不重推。
- **quantball / chapter2 / qstart / bunkerpad / liquidmine** 本轮仅刷新 lastChecked 或已通知过的 CA，不重推。

未收录：@Enter1984Art 宣布 KittyCats 将在 12-06 对 Hooligan 持有者快照并在 Robinhood Chain 免费铸造，但铸造钟点未公布、也无独立项目官网，不与已在库 kitty-cat-rh（@Avel1a）视为同一项目，本轮不收录；@Brookr_Elysium 仍待站点确认，不新开卡。不编造档期。

## 额度
开跑探针后 remaining=471；remainingBefore=472。实际 xReads=24（探针 1 + UF 2 + must_rest 1 + 薄栏 Watch 5 + 薄栏独立 KW 6 + 核心栏 KW 3 + 薄栏 mentions 3 + 其余 mentions 1 + 静号 2）。主路径含探针 22，略超 softCap 18（与 R2401/R2437 同口径，保住薄栏 Watch 全读与六条独立 KW），不低于 minSpend 18。静号 2 次不占 softCap。厚表冻结。算术 472-24=448，结束后 footer remaining=444，扫描期间共享占用 4 次（探针后、UF 首枪前），remainingAfter 以最后 footer 为准。六条薄栏独立 KW 均已跑到。mention 薄栏本轮为 LayerZero / Tape/电路 / GIWA，其余 mentions 为 Robinhood。核心栏本轮为 打新 / 挖矿 / 台子/Meme。距上轮结束时 492，开跑前已被共享占用 20 次。

静号：search_users 不可用。第一枪 userQuery「GIWA launch」（本轮静号栏轮换为 GIWA / index 7）帖进主路径，不记入 silent seen。第二枪因上一轮 deferredHandles 非空，一次 get_users_by_usernames 批量解析 10 个档案，未跑 mentionQuery，未翻页。filter 计 seen=10 / sentToReview=0 / admitted=0 / skipped=10（too_many_posts 10），deferredHandles 清空。主路径由此收录 qsphinx，不计入 silentAccounts.admitted。

Discord Peek 无浏览器，discordPeekDeferred=true，未自行抓取 Discord。

## 软债
Canton https://www.canton.network/ 仍 HTTPS 200，标题 Canton Network | The Public Blockchain for Finance。https://playground.token.works/ 仍 HTTPS 200，标题 Playground · TokenWorks。glazecorp.io 与 www.glazecorp.io 仍 HTTP 429（Vercel Security Checkpoint）；glaze.network 仍跳转至出售页（Stan / standomains，标题 Glaze.Network Is For Sale - Stan）。只刷 lastChecked。

## 面板
https://reboot7454.github.io/early-scout/

## push
- pushSha: 31811ac8ed36bd84d223837196f1f9dac16b1756
- branch: main
- Pages: https://reboot7454.github.io/early-scout/
