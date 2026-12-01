# RESULT R2329

- 时间：2026-12-01 22:24:45 CST（Asia/Shanghai）
- 仓库：Reboot7454/early-scout，面板 https://reboot7454.github.io/early-scout/
- 模式：X 雷达（tight）。写盘前 git pull，远程起点为 26077af（R2328 RESULT，叠在 R2328 收录 600dbb6 之上）。本路升为 R2329。距 R2328 约 28 分钟，按 tight 轮，不是 post-reset-full。
- notify=true（真新收录 1 项：tapebox / 台子/Meme / TapeOut）。库内已提醒过的每日 20:00 CST $RMINE 窗口不重推。本轮未见新的 ≤2h 窗。
- DeepSeek：HTTP 401 invalid api key（request_id 9feb6ec7-4aa1-4f2b-9db8-186a0926ca32），判断/文案/打分为本地兜底（dsFallback=true），未改用高成本模型，未再重试 DeepSeek。
- X 额度：remainingBefore=195，remainingAfter=180，xReads=13（UF 分片 2 + MUST 2 + 瘦栏 24h KW 6 + mentions 2 + 静号 1）。mode=tight，softCap=10，minSpend=10，silentCap=1。开火首读并行批次最高脚注为 194/1000，故 remainingBefore=195（相对 R2328 收工 221，约 26 次被共享额度占用）。收工最后一读脚注 180/1000。本轮实际调用 13 次，195-180=15，比调用次数多 2，属共享额度占用。eveningReserve=0。重置 2026-12-02 08:00 CST。十栏覆盖：六个瘦栏各 1 次独立 24h KW 全部跑到。tight（remainingBefore<200）alloc.kwCore=0，核心栏独立 KW 全部延期，包括上轮已延期的 GO盘。为覆盖 mentionsNext 前两项中的 Tape 与补 DogeEVM，主路径 12 次，略高于 softCap=10，因 UF 分片与 MUST 已各用 2 次且不可回退；软顶是 pacing 不是砍栏借口。无翻页、无额外核验读。未刷厚表分片（agentPad / bnAgent / elysium / freeMint nextStart 未动；elysiumWatch nextStart=283 未改）。薄栏 Watch 名单已不再短，本轮未做全表 from:，官号锚点放进 MUST。已知 NF 跳过不连刷。
- UF：优先查询 machinedotfun / bscaidrop / PulseLaunchpad / localbottomcom / NutshellMarkets 折入 MUST（已知 NF 跳过未再读）。分片自 1362 @Enter_Ghosts 起 walk kept=48（1362–1409 @CAGTxyz），本片无已知 NF 跳过。wrap=false。下轮起点 1410 @blown_xyz。ufCursor=1410。
- 十栏关键词：瘦栏 24h 六组均已跑（命中 LayerZero 13、Tape 25、GIWA 25、DogeEVM 25、BTC 25、Starknet 25；有 next_token 未再翻页）。核心 24h 全部延期（打新 / 挖矿 / 台子/Meme / GO盘 / Elysium）。未补 30m 再加读。laneReads 打新/挖矿/台子/Meme/GO盘/Elysium 均为 false。
- mentions 本轮：Tape / DogeEVM（命中 10/8）。GIWA mentions 留给静号同查询，避免重复。下一轮：GIWA / BTC+Starknet / LayerZero / Elysium。
- 静号：按 R2328 silentNext / 2328%11=7 跑 GIWA（不用 plan --round 2329，以免跳栏）。tight silentCap=1，本连接器无 search_users，只跑 SILENT_MEN_GIWA 24h n=25 未再翻页，未做上一轮 deferred handle 批量解析。filter seen=42，sentToReview=0，admitted=0，skipped=42（too_many_posts 21，already_in_library 12，profile_unresolved 9）。deferredHandles 留给下轮批量解析：SanSanYzz, Adziyro, WadexWorks, MOB_Exchange_, Icp_chinese, agentfly_id, kingjackson_eth, kongtou222。GIWA_by_Upbit 已在库，不列入下轮 deferred。silentNext=DogeEVM。silentAccounts.ran=true。
- 新收录 1 项：meta.newThisRound == 顶层 newThisRound == round2329Added == [tapebox]。focus=false，有 links.x。
  1. tapebox / @tapebox / 台子/Meme / TapeOut / https://x.com/tapebox / https://tapebox-phi.vercel.app/：今日 2026-12-01 21:09:05 CST 建号，仅 6 粉 / 1 帖，首帖今日 22:16 CST。官帖指向官网与 GitHub https://github.com/preciousadepoju/tapebox。官网 HTTPS 200，标题 Tapebox: a free X Layer sandbox for TapeOut builders，与 bio 一致；静态 HTML 未见回链 https://x.com/tapebox，故 siteXMutual=false，但官帖→站点与标题互证充分。产品为 X Layer（chain 196）TapeOut 合约免费沙盒/分叉，带 Playground、水龙头、Explorer。npm 一键为 npx @zevbuilds/tapebox up，包作用域与仓库主人 preciousadepoju 不一致。tapebox.xyz 为空页，不以它为官网。标签 TapeOut/电路板，zoneOf=tape，勿标 Elysium。不是免费铸造窗，也不是 ≤2h。
- 拒收：@TW_Terminal（无独立官网，bio 写 aiming to be，带抽奖，号龄约 8 个月）；@AnubisLayer1（约 3436 粉，偏中后段，未追 anubischain.ai）；评论/转帖号；库内已有 JoseonFun / zayrotrade / AmmoraHQ / deuslaunch / dogstarterhq / layerzeroth / swornfund / elysiumzero_ 等。个人喊单与 KOL 未送审。未对仅提及的 handle 做探索性资料读取。
- 状态更新（非新卡）：
  - runin-ai：MUST 仍见每日 20:00 CST $RMINE 窗宣传，R2226 已提醒，不重推，仍留 ≤2h。
  - emorning：MUST 仍见其继续在 Montra / $EM 上线宣传，R2327 已收录并通知，不重推，不是新的 ≤2h 窗。
  - 上轮新卡 elyflow / horarate / ported / ravq / vydron / murmur / urbanova / czcatz：本轮再见表态或同一 CA，已清 newThisRound，不重推。
  - gloam / @gloamtrade：上轮已按 Starknet 官帖刷过 lastChecked，本轮不重推。
- ≤2h 现为 runin-ai（已提醒，不作为本轮通知理由）。Canton / Glaze / TokenWorks 已刷 lastChecked。挖矿 Watch lastChecked 刷新到本轮。
- 观察名单：tapebox 挂入 UF，并另入 tapeWatch / tapeOutWatch。厚表 nextStart 均未改（elysium 283、agentPad 387、bnAgent 169、freeMint 66）。
- docsSynced=true（bash scripts/sync_docs_panel.sh：根目录 data.json 与 docs/data.json 一并提交；docs 为面板瘦身副本，cands=506）。
- discordPeekDeferred=true（本环境未跑浏览器 Peek，上次 Peek 为 R2322 / 11-28；父进程应立刻补 Discord Peek）。
- 推送：pushSha=f04cef7645ed4b8633906ce9bc071a435531696b，remoteVerified=true。
