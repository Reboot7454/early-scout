# RESULT R2330

- 时间：2026-12-01 22:53:46 CST（Asia/Shanghai）
- 仓库：Reboot7454/early-scout，面板 https://reboot7454.github.io/early-scout/
- 模式：X 雷达（tight）。写盘前 git pull，远程起点为 f04cef7（R2329 收录 Tapebox）。本路升为 R2330。距 R2329 约 28 分钟，按 tight 轮，不是 post-reset-full。
- notify=true（真新收录 1 项：jebi / 台子/Meme / GIWA；库内 Half Family Crits 公开铸造 ≤2h 将截止，此前未就本窗提醒）。库内已提醒过的每日 20:00 CST $RMINE 窗口已过 2 小时，不重推。
- DeepSeek：HTTP 401 invalid api key（request_id ce1f5b38-4029-4a79-be00-a896daa36ab5），判断/文案/打分为本地兜底（dsFallback=true），未改用高成本模型，未再重试 DeepSeek。
- X 额度：remainingBefore=158，remainingAfter=146，xReads=12（UF 分片 2 + MUST 1 + 瘦栏 24h KW 6 + mentions 2 + 静号 1）。mode=tight，softCap=10，minSpend=10，silentCap=1。开火首读脚注 157/1000，故 remainingBefore=158（相对 R2329 收工 180，约 22 次被共享额度占用）。收工最后一读脚注 146/1000。本轮实际调用 12 次，158-146=12，与调用次数一致。eveningReserve=0。重置 2026-12-02 08:00 CST。十栏覆盖：六个瘦栏各 1 次独立 24h KW 全部跑到。tight（remainingBefore<200）alloc.kwCore=0，核心栏独立 KW 全部延期。主路径 11 次，略高于 softCap=10，因 40 柄 UF 查询长 792 必须拆成 UF_S1/S2；软顶是 pacing 不是砍栏借口。另 silent 1 次不占 softCap。无翻页、无额外核验读、无探索性资料读取。未刷厚表分片（agentPad / bnAgent / elysium / freeMint nextStart 未动；elysiumWatch nextStart=283 未改）。薄栏 Watch 名单已不再短，本轮未做全表 from:，官号锚点放进 MUST。本片无 NF skip。
- UF：分片自 1410 @blown_xyz 起 walk kept=40（1410–1449 @zoku_club），本片无已知 NF 跳过。40 柄 from: 查询长 792，拆成 UF_S1/S2 各 20。wrap=false。下轮起点 1450 @stirrupmarkets。ufCursor=1450。MUST1 打包 ≤2h / 官号 / 近新卡（含 RuninAI_com、tapebox），30 柄一次读完。
- 十栏关键词：瘦栏 24h 六组均已跑（命中 LayerZero 13、Tape 25、GIWA 25、DogeEVM 25、BTC 25、Starknet 25；有 next_token 未再翻页；Starknet 栏大量 Bramble 鸟类噪声，不是 Bramble_fi）。核心 24h 全部延期（打新 / 挖矿 / 台子/Meme / GO盘 / Elysium）。未补 30m 再加读。laneReads 打新/挖矿/台子/Meme/GO盘/Elysium 均为 false。
- mentions 本轮：GIWA / BTC+Starknet（命中 25/25）。下一轮：LayerZero / Elysium / Tape / DogeEVM。
- 静号：按 R2329 silentNext / 2329%11=8 跑 DogeEVM（不用 plan --round 2330，以免跳栏）。tight silentCap=1，本连接器无 search_users，只跑 SILENT_MEN_DOGE 24h n=4 未再翻页，未做上一轮 deferred handle 批量解析。filter seen=16，sentToReview=0，admitted=0，skipped=16（too_many_posts 5，already_in_library 3，profile_unresolved 8）。deferredHandles 留给下轮：SanSanYzz, Adziyro, WadexWorks, MOB_Exchange_, Icp_chinese, agentfly_id, kingjackson_eth, kongtou222。silentNext=BTC。silentAccounts.ran=true。
- 新收录 1 项：meta.newThisRound == 顶层 newThisRound == round2330Added == [jebi]。focus=false，有 links.x。
  1. jebi / @jebi_giwa / 台子/Meme / GIWA / https://x.com/jebi_giwa / https://jebi.app/：建号 2026-08-27 15:21:27 CST，本轮 139 粉 / 23 帖。资料栏写 Live on GIWA，由 @GIWA_by_Upbit 的 GASOK 孵化。官网 HTTPS 200，标题与产品描述和 bio 一致；静态页未见 https://x.com/jebi_giwa 回链，故 siteXMutual=false，但官帖与资料栏均指向该站点。本轮两则官帖：一则官宣与 @AmmoraHQ 合作，Ammora 发射代币买入已成为 JEBI 积木；一则指向免费 JEBI GOURD 测试网铸造 https://jebi.app/b/cqkd3ecv（GIWA Sepolia chain 91342，仅 gas，Dojang 验证钱包可代付 gas；铸造页写 GOURD 合约 0xf91df55310f03943e5ae8737d0f68fe137819692，卡片发布于 2026-11-29，本轮见 5 次运行）。这是测试网演示，不是主网铸造窗，也不是 ≤2h。zoneOf=scout，勿标 Elysium。
- 拒收：未对仅第三方提及、未做独立官网核验的 handle 做探索性资料读取（含 TheEyesBTC、itsdonnyok / SODA、StealthOS_xyz、BasedMiningCo、ParnianCoin、Daejinxyz）。@TW_Terminal 上轮已拒收，本轮 posts=21 按 too_many_posts 跳过。@dogstarterhq / @bark_swap / @DogeOS 已在库。评论号 GilbertjasonwqQ、network_surgeon、GgsRayan 未送审。giwafun.xyz 官帖虽称 Sepolia 合约已部署，官网仍写无合约、发射关闭，只刷新 giwa-fun，不新收、不重推。
- 状态更新（非新卡）：
  - halfdotfamily：官网 https://half.family 与 https://half.family/crits HTTPS 200，首页标 PUBLIC MINT LIVE，页标题 Crits · November 30, 4 PM UTC，并回链 https://x.com/halfdotfamily 与 OpenSea 合集 https://opensea.io/collection/half-family-crits/overview。官帖 2026-12-01 18:04 CST（https://x.com/halfdotfamily/status/2127705334114623910）称还剩 6 小时、已铸 21 枚。按页标题与该倒计时互推约 2026-12-02 00:00 CST 截止；本轮 22:51 CST 复核时约还剩 1 小时，属 ≤2h。本轮未核到铸造合约，勿编造 CA。此前 lastChecked 停在 2026-11-14，未就本公开铸造窗提醒，作为本轮通知理由之一。
  - runin-ai：MUST 仍见每日 20:00 CST $RMINE 窗宣传，R2226 已提醒，不重推。本轮复核已过该窗 2 小时，le2h=false。
  - secretwiz-rgb：第三方转述 2026-12-02 21:00 CST 在 MASKED 开铸（WL 免费 + 1800 sats，公售 3 美元），距开铸约 22 小时，未见本窗自有官帖核验，不是 ≤2h，不重推。
  - giwa-fun：官帖称核心合约与 Uniswap V3 已部署到 GIWA Sepolia，官网仍写无合约、发射关闭，只刷 lastChecked，不重推。
  - tapebox：MUST 再见官帖转发介绍与 npm 一键，不是铸造窗，已清 newThisRound，不重推。
  - emorning / GIWAUP：继续宣传已上线或主网日开铸，不是新的 ≤2h 窗，不重推。
- ≤2h 现为 halfdotfamily（本窗此前未提醒，作为通知理由）。Canton / Glaze / TokenWorks 已刷 lastChecked。挖矿 Watch lastChecked 刷新到本轮。
- 观察名单：jebi 挂入 UF，并另入 giwaWatch。厚表 nextStart 均未改（elysium 283、agentPad 387、bnAgent 169、freeMint 66）。
- docsSynced=true（bash scripts/sync_docs_panel.sh：根目录 data.json 与 docs/data.json 一并提交）。
- discordPeekDeferred=true（本环境未跑浏览器 Peek，上次 Peek 为 R2322 / 11-28；父进程应立刻补 Discord Peek）。
- 推送：pushSha=76e341596e2a09e423a9143ba81a7adbbb9ba988，remoteVerified=true。
