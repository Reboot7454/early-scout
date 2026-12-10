# RESULT R2764

- 时间：2026-12-10 16:19 CST
- 重叠检查：开跑 16:06 CST 无 _r2764* 目录、无运行中的 early-scout 雷达流水线进程；两个已跟踪 pyc 被删导致 git pull --rebase 报 unstaged changes → git checkout -- 恢复 scripts/__pycache__ 两个 pyc 后 git pull：Already up to date（HEAD = origin/main = 0e0f954）；未跟踪文件未动 → 无重叠，开跑 R2764。UF 只启动 1 个 uf_tweets 进程。写库前 16:16 CST git fetch：远端 main 仍 0e0f954。
- provider: getxapi（开跑 x_budget：共享 stored remaining 192 → mode tight / softCap 10 / minSpend 10 / silentCap 1；用付费 GetXAPI 按 ample 力度扫全栏。未调用共享 X 连接器，未申请审批，xBlocked=false。）
- xBlocked: false
- xReads: 293（共享 0 + GetXAPI 主扫 293：UF user/tweets 逐号 50、必盯 user/tweets 逐号 227、六薄栏独立 KW 6、核心栏 KW 5、薄栏 mentions 3（DogeEVM / LayerZero / BTC）、其余 mentions 1（Elysium）、静号 1（GO盘 user-search "GO launch"））。另：关注图谱 70（本轮 16:07 CST 实跑）；候选复核 user/tweets 29 + user/info 29；账户查询 2。
- remainingBefore: 192（共享）；remaining: 192（共享，本轮未用）；mode: tight（共享）→ GetXAPI ample
- softCap 10 / minSpend 10；silentCap 1
- GetXAPI: 开跑 balance_total 21.227 → 收盘 20.806；本轮 spendUsdEst≈0.421（含关注图谱与候选复核）。
- ufCursor: 2100 @novemberrain_rh → 2149 @jesterdotfun（50 号），next=2150 @blackwater_z26；片内与薄栏必盯重叠 5 号（Zer0_Machines / kangozro / tapemineworld / SleeperDragons / Chimi_Giwa），只在 UF 读一次 → 必盯 227 号
- laneReads: UF user/tweets 50（37 成功 / 13 个 404）；必盯 user/tweets 227（18 段；207 成功 / 20 个 404）；六薄栏独立 KW 6 全部跑到（LayerZero / Tape/电路 / GIWA / DogeEVM / BTC / Starknet）；核心栏 5（打新、挖矿、台子/Meme、GO盘、Elysium；打新首次 429，退避 5s 后成功）；薄栏 mentions DogeEVM / LayerZero / BTC 3；其余 mentions Elysium 1；静号 GO盘 user-search "GO launch" 1
- kwDeferred: []
- admissionRuleApplied: true（实际发送的筛选提示 _r2764_x/ds_prompt.json 经 python3 scripts/ensure_admission_rule.py 打印 admissionRuleApplied=true；「规则：」最前面为 ADMISSION_RULE.md 6 条原文，含「没有具体 mint/预售钟点，不能因此不收录」。）
- timelineBuilder: scripts/build_cand_timeline.py（--round-dir _r2764_x --tweets _r2764_x/review_tweets.json --info _r2764_x/review_info.json --sources _r2764_x/cand_sources.json → _r2764_x/cand_info.txt、cand_tweets.txt；handles=22）
- enforceAdmissionAfterDs: true（DeepSeek 返回之后、写 data.json 之前运行 python3 scripts/enforce_admission_after_ds.py --decisions _r2764_x/ds_out_off.txt --evidence _r2764_x/review_info.json --evidence _r2764_x/review_tweets.json --library data.json --report _r2764_x/enforce_admission.json → candidates=22 overrides=0 overrideHandles=[]）

## 新收录

- 1 张：strays-nft｜strays｜@0xstraysnft｜打新｜focus:false｜links.x=https://x.com/0xstraysnft｜candidate.round=2764
  - 理由：本轮关注图谱 smart 新增；官号原创帖 11-25 22:30 CST「pikastrays coming soon」、12-03 23:01 CST「strays mint page nearly done supply 69k」、12-05 01:31 CST「10 gtd wl」、12-10 02:30 CST「minting a pussy is gonna be a movie」；未见官号宣布 mint 已开；DeepSeek 带 ADMISSION_RULE 原文筛选 admit。
- meta.newThisRound=["strays-nft"]；meta.round2764Added=["strays-nft"]；上一轮 newThisRound 为空（15:59 Discord 补漏三张卡片 newThisRound=false），无需清除。
- DS 判 admit 但未建卡：@Robn_NFT（Discord gap_11）。官号 12-07 12:48 CST「hood's open. ogs mint free.」；OpenSea drop mintStatus=MINTING，公售阶段 2026-12-07 17:00 CST 起，已铸 1,558/5,555，二级在售 82 件 → 已开铸，按「已发币上线…仍不收」及 R2759「已开铸」先例不建卡。

## 观察名单重判（R2763 观察名单 12 个，本轮全部重新拉取官号 user/info + user/tweets）

- @QwaddlePad → watch（NFT launchpad/marketplace 基础设施）
- @buisb_ai → watch（CAS20 发射台基础设施；官帖「We are here Waiting #CAS20」）
- @aevionlabs → watch（研发工作室 + SOLSPARK 发币台子；无新证据表明非基础设施）
- @gremlinzz_co → watch（GetXAPI 仍 404）
- @StarkQuanta → watch（GetXAPI 仍 404）
- @nooddies_hood → watch（官号 0 帖，bio 无预告用语）
- @AbraxusAvatars → watch（Zealy 活动与供应调整，无 mint 预告）
- @LeanLaunchSol → watch（Solana launchpad 台子；无新证据表明非基础设施）
- @porter_pad → watch（0 帖，Solana 抗量子发币基础设施）
- @hiendexe → watch（官号 2 帖仅寒暄，无预告）
- @zerogasnft → watch（0 帖，bio 无预告）
- @CinderboundNFT → watch（0 帖，bio 叙事，无预告）

## 其他候选

- watch：@GRIDRIVALSRH（Discord gap_10；官号自述「it's just an idea right now」）、@qybertechHQ（关注图谱 big 新增；0 帖）
- reject：@KenomicAI（AI 发币平台基础设施；第三方称 free mint，官号未确认）、@useapprvd（行情分析号）、@Proofmintio（GPU 挖矿已上线）、@FelineFiendz（2022 年老项目）、@runesbiz（无预告）、@__sorh（个人号）

## ≤2h 窗口

- 本轮窗口 16:06–18:06 CST。
- 无新的官号确认 ≤2h 窗口（DS le2h []）。Qrystal 19:00 CST、Quantum Hood 20:00 CST、Hood Pixel Army 22:00 CST 均 >2h。

## silentAccounts

- ran: true（GO盘，scripts/silent_accounts.py plan --round 2764 → userQuery "GO launch"）
- GetXAPI user/search 返回 20 个用户
- seen 20 / sentToReview 0 / admitted 0 / skipped 20（posts_unknown 20）
- 20 个多为老牌 GO Launcher / 营销 / 太空发射号；唯一加密相关 @golaunchdotdev 为 Solana 拍照发币台子（基础设施）

## followGraph

- ran: true（本轮 16:07 CST 实际运行 python3 scripts/follow_graph_scan.py；对比底稿 _r2764_x/fg_baseline_snapshot_r2763close.json = R2763 收盘快照；结果 _r2764_x/follow_graph_last_result_r2764.json）
- newSmartFollows 2（@0xstraysnft、@MakeITFnF 交易 clan）/ newBigFollowers 82（多为空号/个人号/spam）
- admitted 1（strays-nft）

## Discord 补漏

- discordRawDiff：已运行 python3 scripts/discord_raw_diff.py（pendingNotInLibrary=2362）
- 本轮从 Discord 已抓取内容收录 0 张
- raw/ 最新抓取 12-10 15:54 CST（catchup_*.json），已被 15:59 CST Discord 补漏处理 → 无更新抓取 → discordPeekDeferred=true（需要父侧用浏览器补抓 Discord）

## 软债

- www.canton.network 200；glazecorp.io 429；playground.token.works 200（16:09 CST 探测）→ cantonPadWatch / glazeWatch / tokenWorksPlaygroundWatch lastChecked 2026-12-10 16:17 CST

## 面板

- docsSynced: true（bash scripts/sync_docs_panel.sh，docs round=2764，added=['strays-nft']）
- meta.round 2764；meta.previousRound 2763；meta.newThisRound=["strays-nft"]
- meta.ufCursorR2764 写入（next 2150 @blackwater_z26）；meta.silentNext=LayerZero；meta.mentionsNext=["Starknet","Tape/电路","GIWA"]；meta.mentionsNextRest=["打新"]
- 写入前备份 _r2764_x/data_pre_apply_r2764.json

## notify

- notify: true（真新收录 1 张）
- alert：
  【早期打新雷达 R2764】新收录 1 张：strays（@0xstraysnft，打新）— 关注图谱 smart 新增；官号原创帖「pikastrays coming soon」「strays mint page nearly done supply 69k」「10 gtd wl」，未见 mint 已开。DS 另判 admit 的 @Robn_NFT 经 OpenSea 核实已开铸（1,558/5,555），不建卡。无 ≤2h 官号确认开盘。面板 https://reboot7454.github.io/early-scout/

## 下一轮轮换（R2765）

- ufNext: 2150 @blackwater_z26
- mentionsNext: ["Starknet", "Tape/电路", "GIWA"]；mentionsNextRest: ["打新"]
- silentNext: LayerZero（scripts/silent_accounts.py plan --round 2765 → "LayerZero OFT"）

- dsNote: DeepSeek deepseek-flash：筛选思考开启 finish=length、content 为空 → 立刻思考关闭 + json_object 重试成功（admit 2 / watch 15 / reject 5）。dsFallback=false
- 异常：
 1. 开跑 git pull --rebase 因两个已跟踪 pyc 被删失败，git checkout -- 恢复后 pull 成功。
 2. DeepSeek 筛选思考开启 finish=length 空结果，按规则立刻思考关闭 + json_object 重试成功。
 3. DeepSeek 判 admit @Robn_NFT，但 OpenSea 显示 mint 进行中（已铸 1,558/5,555，公售自 12-07 17:00 CST）→ 本轮按已开铸不建卡，供复核。
 4. UF 50 号：37 成功 / 13 个 404；必盯 227 号：207 成功 / 20 个 404（只记录未删名单）。候选复核 @gremlinzz_co、@StarkQuanta、@bithoodNFT_ 404。
 5. scripts/silent_accounts.py filter 首跑 seen=0：GetXAPI 用户对象字段为 userName，补 username 字段后重跑 seen=20。
 6. Discord raw/ 无 12-10 15:54 CST 之后的新抓取 → discordPeekDeferred=true。

- pushSha: 3d55a0f（数据 + docs + follow_graph + RESULT 同一提交）
