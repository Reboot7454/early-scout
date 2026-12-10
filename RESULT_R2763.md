# RESULT R2763

- 时间：2026-12-10 15:45 CST
- 重叠检查：开跑 15:32 CST git pull：Already up to date（远端 main = 664041e，15:29 CST HANDOFF 更新）；无 _r2763* 目录、无其他轮次雷达流水线进程；data.json meta.round=2762 → 无重叠，开跑 R2763。UF 只启动 1 个 uf_tweets 进程。写库前 15:43 CST 再 git pull：Already up to date，meta.round 仍 2762。
- provider: getxapi（开跑 x_budget：共享 stored remaining 192 → mode tight / softCap 10 / minSpend 10 / silentCap 1；用付费 GetXAPI 按 ample 力度扫全栏。未调用共享 X 连接器，未申请审批，xBlocked=false。）
- xBlocked: false
- xReads: 295（共享 0 + GetXAPI 主扫 295：UF user/tweets 逐号 50、必盯 user/tweets 逐号 229、六薄栏独立 KW 6、核心栏 KW 5、薄栏 mentions 3（Starknet / Tape/电路 / GIWA）、其余 mentions 1（GO盘）、静号 1（台子/Meme user-search "launchpad"））。另：关注图谱 70（本轮 15:33 CST 实跑）；候选复核 user/tweets 14 + user/info 14；账户查询 2。
- remainingBefore: 192（共享）；remaining: 192（共享，本轮未用）；mode: tight（共享）→ GetXAPI ample
- softCap 10 / minSpend 10；silentCap 1
- GetXAPI: 开跑 balance_total 21.62 → 收盘 21.227；本轮 spendUsdEst≈0.393（含关注图谱与候选复核）。
- ufCursor: 2050 @EmberfallGiwa → 2099 @shojifun（50 号），next=2100 @novemberrain_rh；片内与薄栏必盯重叠 3 号（EmberfallGiwa / GiwaterFinance / SiliCube_DeWEB），只在 UF 读一次 → 必盯 229 号
- laneReads: UF user/tweets 50（38 成功 / 12 个 404）；必盯 user/tweets 229（18 段；210 成功 / 19 个 404）；六薄栏独立 KW 6 全部跑到（LayerZero / Tape/电路 / GIWA / DogeEVM / BTC / Starknet）；核心栏 5（打新、挖矿、台子/Meme、GO盘、Elysium）；薄栏 mentions Starknet / Tape/电路 / GIWA 3；其余 mentions GO盘 1；静号 台子/Meme user-search "launchpad" 1
- kwDeferred: []
- admissionRuleApplied: true（实际发送的筛选提示 _r2763_x/ds_prompt.json 经 python3 scripts/ensure_admission_rule.py 打印 admissionRuleApplied=true；「规则：」最前面为 ADMISSION_RULE.md 6 条原文，含「没有具体 mint/预售钟点，不能因此不收录」。本轮无新收录，未单独调用文案 DeepSeek。）
- timelineBuilder: scripts/build_cand_timeline.py（--round-dir _r2763_x --tweets _r2763_x/review_tweets.json --info _r2763_x/review_info.json --sources _r2763_x/cand_sources.json → _r2763_x/cand_info.txt、cand_tweets.txt）
- enforceAdmissionAfterDs: true（DeepSeek 返回之后、写 data.json 之前运行 python3 scripts/enforce_admission_after_ds.py --decisions _r2763_x/ds_out_off.txt --evidence _r2763_x/review_info.json --evidence _r2763_x/review_tweets.json --library data.json --report _r2763_x/enforce_admission.json → candidates=14 overrides=0 overrideHandles=[]）

## 新收录

- 0 张。meta.newThisRound=[]；meta.round2763Added=[]；R2762 的 6 张卡 newThisRound 已清为 false。
- DeepSeek（思考关闭 + json_object）输出 admit 2：@LeanLaunchSol、@aevionlabs，理由都是「官号原创含 coming soon 上线语境」。两者都是发币台子/工作室：@LeanLaunchSol bio「Launch Solana coins straight to the DEX…」官帖「leanlaunch is a Solana launchpad…」；@aevionlabs bio「Independent research & development studio…」官帖「SOLSPARK. A new token launch experience」。按 ADMISSION_RULE「已发币上线、老项目、个人号、基础设施、游戏，仍不收」和 HANDOFF 漏洞 1 说明（基础设施/台子/工作室不因 coming soon 收录；@aevionlabs 保持 watch），本轮不建卡，继续列观察。机械复核脚本也没有覆盖它们（DS 已判 admit）。
- 库内 quantum-rats-nft、hood-roost 未删未改（只随上一轮 newThisRound 标记清除改了 quantum-rats-nft 的 newThisRound/tags）。

## 观察名单重判（R2762 观察名单 9 个，本轮全部重新拉取官号 user/info + user/tweets）

- @QwaddlePad → watch（NFT launchpad/marketplace 基础设施；官帖仅自我介绍）
- @buisb_ai → watch（CAS20 发射台基础设施；官帖「When #CAS20 goes live, @buisb_ai will be ready…」）
- @aevionlabs → watch（研发工作室；12-10 15:36 CST 新帖「Introducing SOLSPARK. A new token launch experience built for Solana」；DS 判 admit → 按基础设施不收）
- @gremlinzz_co → watch（GetXAPI 仍 404，无法核实官号）
- @StarkQuanta → watch（GetXAPI 仍 404，无法核实官号）
- @nooddies_hood → watch（官号 0 帖，bio 无预告用语）
- @AbraxusAvatars → watch（官帖为 Zealy 活动与供应调整，无 mint 预告）
- @LeanLaunchSol → watch（Solana launchpad 台子；官帖 12-10 15:07 CST「… coming soon」；DS 判 admit → 按基础设施不收）
- @porter_pad → watch（0 帖，bio 为 Solana 抗量子发币基础设施）

## 其他候选

- watch：@hiendexe（Discord a3_2；官号 2 帖仅寒暄，bio「… now an NFT collection. robinhood chain」，无预告）、@zerogasnft（Discord a3_4；0 帖，bio「gasless onchain nfts on Robinhood」，无预告）、@CinderboundNFT（Discord a3_5；0 帖，bio 叙事「Claim your spark…」，无预告）
- reject：@RongUpTop（$RONGUP 已发币，CA 已公布）、@getkumori（官号 12-10 01:32 CST「Kumori is live」，Elysium 隐私账户基础设施）
- 关注图谱项目样：@Nauronwallet / @pyra_agent / @AnulusNetwork / @useostrakon / @quantumapping / @clairbot_agent 基础设施；@QINUSHRINCS / @neuralesefun 带 CA 已发币 → 不收

## ≤2h 窗口

- 本轮窗口 15:32–17:32 CST。
- 无新的官号确认 ≤2h 窗口（DS le2h []）。Qrystal 19:00 CST、Quantum Hood 20:00 CST、Hood Pixel Army 22:00 CST 均 >2h。

## silentAccounts

- ran: true（台子/Meme，scripts/silent_accounts.py plan --round 2763 → userQuery "launchpad"）
- GetXAPI user/search 返回 20 个用户
- seen 20 / sentToReview 0 / admitted 0 / skipped 20（posts_unknown 20）

## followGraph

- ran: true（本轮 15:33 CST 实际运行 python3 scripts/follow_graph_scan.py；对比底稿 _r2763_x/fg_baseline_snapshot_r2762close.json = R2762 收盘快照；结果 _r2763_x/follow_graph_last_result_r2763.json）
- newSmartFollows 11 / newBigFollowers 71
- admitted 0

## Discord 补漏

- discordRawDiff：已运行 python3 scripts/discord_raw_diff.py（开跑 pendingNotInLibrary=2306；收盘复跑 2306）
- 本轮从 Discord 已抓取内容收录 0 张（送审 Discord 来源候选：@hiendexe / @zerogasnft / @CinderboundNFT → watch；@RongUpTop / @getkumori → reject）
- raw/ 24 个文件 mtime 全为 12-10 12:40 CST → 无更新抓取 → discordPeekDeferred=true（需要父侧用浏览器补抓 Discord）

## 软债

- www.canton.network 200；glazecorp.io 429；playground.token.works 200（15:34 CST 探测）→ cantonPadWatch / glazeWatch / tokenWorksPlaygroundWatch lastChecked 2026-12-10 15:43 CST

## 面板

- docsSynced: true（bash scripts/sync_docs_panel.sh，docs round=2763，added=[]）
- meta.round 2763；meta.previousRound 2762；meta.newThisRound=[]；meta.round2763Added=[]
- meta.ufCursorR2763 写入（next 2100 @novemberrain_rh）；meta.silentNext=GO盘；meta.mentionsNext=["DogeEVM","LayerZero","BTC"]；meta.mentionsNextRest=["Elysium"]
- 写入前备份 _r2763_x/data_pre_apply_r2763.json

## notify

- notify: false（0 新收录；无 ≤2h 窗口）

## 下一轮轮换（R2764）

- ufNext: 2100 @novemberrain_rh
- mentionsNext: ["DogeEVM", "LayerZero", "BTC"]；mentionsNextRest: ["Elysium"]
- silentNext: GO盘（scripts/silent_accounts.py plan --round 2764 → "GO launch"）

- dsNote: DeepSeek deepseek-flash：筛选思考开启 finish=length、content 为空 → 思考关闭 + json_object 成功（admit 2 / watch 11 / reject 1，admit 2 均为基础设施台子，未建卡）。dsFallback=false
- 异常：
 1. DeepSeek 筛选思考开启 finish=length 空结果，按规则立刻思考关闭 + json_object 重试成功。
 2. DeepSeek 把两个 launchpad/工作室（@LeanLaunchSol、@aevionlabs）判 admit，与「基础设施不收」冲突；本轮按 ADMISSION_RULE 不建卡，列观察，供复核。
 3. UF 50 号：38 成功 / 12 个 404；必盯 229 号：210 成功 / 19 个 404（只记录未删名单）。
 4. 候选复核 @gremlinzz_co、@StarkQuanta 仍 404。
 5. Discord raw/ 无 12-10 12:40 CST 之后的新抓取 → discordPeekDeferred=true。

- pushSha: 434af7e（数据 + docs + follow_graph + RESULT 同一提交）
