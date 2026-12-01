# RESULT R2331

- 时间：2026-12-01 23:30:48 CST（Asia/Shanghai）
- 仓库：Reboot7454/early-scout，面板 https://reboot7454.github.io/early-scout/
- 模式：X 雷达（tight）。写盘前 git pull，远程已是最新（R2330 tip 6d886ff）。本路升为 R2331。距 R2330 约 28 分钟，按 tight 轮，不是 post-reset-full。
- notify=true（真新收录 4 项：isobath、quid-protocol、obyx、avenza）。库内 Half Family Crits 公开铸造仍 LIVE、约 2026-12-02 00:00 CST 截止、本轮复核时仍属 ≤2h，但 R2330 已就本窗提醒，本轮不重推。Hood Havoc FCFS 日程仍约 00:00 CST，本轮仅见 “mint start 前会更新” 的回复、未见开铸官宣，不按新窗提醒。库内已提醒过的每日 20:00 CST $RMINE 窗口已过，不重推。
- DeepSeek：HTTP 401 invalid api key（request_id 3e7ac394-1130-42d0-9b4d-f5f9682e1036；密钥尾 e5bb），判断/文案/打分为本地兜底（dsFallback=true），未改用高成本模型，未再重试 DeepSeek。
- X 额度：remainingBefore=118，remainingAfter=106，xReads=12（UF 分片 2 + MUST 1 + 瘦栏 24h KW 6 + mentions 2 + 静号 1）。mode=tight，softCap=10，minSpend=10，silentCap=1。开火首读脚注 117/1000，故 remainingBefore=118（相对 R2330 收工 146，约 28 次被共享额度占用）。收工最后一读脚注 106/1000。本轮实际调用 12 次，118-106=12，与调用次数一致。eveningReserve=0。重置 2026-12-02 08:00 CST。十栏覆盖：六个瘦栏各 1 次独立 24h KW 全部跑到。tight（remainingBefore<200）alloc.kwCore=0，核心栏独立 KW 全部延期。主路径 11 次，略高于 softCap=10，因 40 柄 UF 查询偏长必须拆成 UF_S1/S2；软顶是 pacing 不是砍栏借口。另 silent 1 次不占 softCap。无翻页、无额外核验读、无探索性资料读取。未刷厚表分片（agentPad / bnAgent / elysium / freeMint nextStart 未动；elysiumWatch nextStart=283 未改）。薄栏 Watch 名单已不再短，本轮未做全表 from:，官号锚点放进 MUST。本片无 NF skip。
- UF：分片自 1450 @stirrupmarkets 起 walk kept=40（1450–1489 @UseKinPad），本片无已知 NF 跳过。40 柄 from: 查询偏长，拆成 UF_S1/S2 各 20。wrap=false。下轮起点 1490 @DotHoodDomain。ufCursor=1490。MUST1 打包 ≤2h / 官号 / 近新卡（含 halfdotfamily、HoodHavocNFTS、jebi_giwa、Giwa_fun），30 柄一次读完。
- 十栏关键词：瘦栏 24h 六组均已跑（命中 LayerZero 13、Tape 25、GIWA 25、DogeEVM 25、BTC 25、Starknet 25；有 next_token 未再翻页；Starknet 栏大量 Bramble 鸟类噪声）。核心 24h 全部延期（打新 / 挖矿 / 台子/Meme / GO盘 / Elysium）。未补 30m 再加读。laneReads 打新/挖矿/台子/Meme/GO盘/Elysium 均为 false。
- mentions 本轮：LayerZero / Elysium（命中 25/25）。下一轮：Tape / DogeEVM。
- 静号：按 R2330 silentNext=BTC 跑本轮（不用 plan --round 2331，以免跳到 Starknet）。tight silentCap=1，本连接器无 search_users，只跑 SILENT_MEN_BTC 24h n=23 未再翻页，未做上一轮 deferred handle 批量解析。filter seen=52，sentToReview=0，admitted=0，skipped=52（多为 profile_unresolved / already_in_library / too_many_posts）。deferredHandles 留给下轮：MasterChiefNFTs, eddietardio, MrBlack4384, itsdonnyok, sanjfomojis, BasedMiningCo, ParnianCoin, wbk518, TheEyesBTC, backseats_eth。上一轮排队柄进入 deferredOverflow。silentNext=Starknet。silentAccounts.ran=true / seen=52 / sentToReview=0 / admitted=0 / skipped=52。
- 新收录 4 项：meta.newThisRound == 顶层 newThisRound == round2331Added == [isobath, quid-protocol, obyx, avenza]。focus=false，均有 links.x。
  1. isobath / @useisobath / Elysium生态 / https://x.com/useisobath / https://useisobath.xyz/：建号 2026-12-01 00:58:42 CST，本轮 60 粉 / 43 帖。官网 HTTPS 200，回链官推，siteXMutual=true。自称按 Hyperliquid 盘口深度与 Elysium AMM 定借贷参数，HYPE 借贷市场自称已在 Elysium 上线（低上限）。$ISOB 合约 0x23e65C8A6fDe43045673ff60f6d48Fa73d41fe6d 在 rpc.elysium.kinetiq.xyz（chainId 0x1863d=99901）eth_getCode 为完整 ERC20 字节码；购买入口为 Ascend。官帖称通向 HyperCore 的对冲清算仍是路线图。不是免费铸造，不是 ≤2h。zoneOf=Elysium。
  2. quid-protocol / @QuidProtocol / Elysium生态 / https://x.com/QuidProtocol / https://quidprotocol.fun/：建号 2026-12-01 22:27:13 CST（约 1 小时），本轮 0 粉 / 2 帖。官网 HTTPS 200，回链官推，siteXMutual=true。站点写预上线，$QUID 将经 Montra 上线、日期先在 X 公布，现时无代币，CA 上线时才公布。本轮在 Elysium 对站点列出的 0x1d1c51b9d07fd27d36412a2b66cc23d19eb3e518、0xe2e105d3f7209a9da11f83ccf3e7398a753823f1 等地址读到合约代码，未逐一审计、未核实功能。代币 CA 尚未公布，勿编造。不是 ≤2h。zoneOf=Elysium。
  3. obyx / @Obyx_Vault / 台子/Meme / Elysium / https://x.com/Obyx_Vault / https://www.obyx.app/：建号 2026-11-29 19:44:20 CST，本轮 11 粉 / 10 帖。产品站 HTTPS 200，回链官推，siteXMutual=true；节点显示 0 Vaults / 0 Memories。$OBYX 合约 0xb037451b9ef91f0bf69eeeffb9236d0c38ee0436 在 Montra 上线（抓取时约 45 分钟前），Elysium 上为 EIP-1167 最小代理（实现 0x10b0292fb853966d3039d80bbef98b1a9507f55f）。Montra 页回链官推与官网。不是免费铸造。勿编造价格。zoneOf=Elysium。
  4. avenza / @Avenzafinance / 台子/Meme / Tape / https://x.com/Avenzafinance / https://avenzafinance.site/：建号 2026-12-01 02:23:36 CST，本轮 5 粉 / 10 帖。官网 HTTPS 200，自称在 X Layer 用 TapeOut 电路做企业 USDC 结算；静态页未见回链官推，siteXMutual=false。无公开 CA。不要标 Elysium。不是铸造窗，不是 ≤2h。zoneOf=scout，ecosystem=Tape。
- 拒收：heyelyai / https://heyely.si/ 仅为 “Building on Elysium” 的 AI 产品，未见 Elysium 部署或代币，不标 Elysium、不收录。MatrixAGentAI 站点仅为 Twigpine 占位、未见回链官推，尽管链上有最小代理，不收录。未对仅第三方提及、未做独立官网核验的 handle 做探索性资料读取（含 TheEyesBTC、itsdonnyok、BasedMiningCo、ParnianCoin 等静号提及）。
- 状态更新（非新卡）：
  - halfdotfamily：MUST 本窗 0 帖。公开铸造仍 LIVE，约 2026-12-02 00:00 CST 截止，本轮复核时仍属 ≤2h。R2330 已提醒，本轮不重推。仍未核到 CA。
  - hood-havoc：MUST 仅见 “will be update before mint start”。FCFS 日程仍约 00:00 CST，未见开铸官宣，不重推。
  - runin-ai：每日 20:00 CST $RMINE 窗已过，此前已提醒，不重推。
  - secretwiz-rgb：第三方仍转述 2026-12-02 21:00 CST 开铸，约 22 小时后，未见本窗自有官帖，不是 ≤2h，不重推。
  - giwa-fun：MUST 再见 Sepolia first launch TEST 与 Elysium 2% 燃烧宣传，仍非主网 LIVE 发射窗，不重推。
  - jebi：再见测试网 / 扩展相关官帖。R2330 已收录，已清 newThisRound，不重推。
  - tapebox / emorning / supanova-app / garuda-markets：仅刷新 lastChecked / whatsNew，不重推。
  - Canton / Glaze / TokenWorks：只刷 lastChecked。
- 同步：docsSynced=true（bash scripts/sync_docs_panel.sh，data.json 与 docs/data.json 一并提交 main）。
- Discord Peek：discordPeekDeferred=true（本环境未跑浏览器 Peek，上次 Peek 为 R2322 / 11-28）。
- 跳过：未买、未签、未提交交易。未改历史卡身份，只刷新 lastChecked / whatsNew / 日程。厚表 nextStart 未改。
- 推送：pushSha=67e250a0f45e1b4d726054562a7d6e273f725bd9，remoteVerified=true（origin/main 已与 HEAD 一致）。
