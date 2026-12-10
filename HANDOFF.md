# Early Scout 交接简报（换号续跑）

## GetXAPI 额度紧即付费（2026-12-08 22:23 CST）
用户明确：共享额度紧就用付费 GetXAPI，没钱会充值，只管扫。覆盖旧规则「仅 remaining=0 才 GetXAPI」。共享 tight/near-exhausted/zero-x 或不够 minSpend → 立刻 GetXAPI + ample 力度；例行 prompt 已同步。密钥路径不变。


> 生成：2026-10-19（Asia/Shanghai）｜旧号 agent：小七｜当前库内轮次：**R238**｜候选约 **656**  
> 面板：https://reboot7454.github.io/early-scout/  
> 仓库：https://github.com/Reboot7454/early-scout （push `data.json` → `main`；本 box 曾以 **Reboot7454** `gh` 登录）

## 1. 目标与节奏

- 早期打新雷达：尽量早期为第一标准；六栏等量扫描，**禁止 Elysium / 单链偏科**。
- 例行：`@every 35m`（可灵活 ±10m）。用包内 `ROUTINE_PROMPT.txt` **原文**在新号建例行；**不要**恢复全量 X 账号时间线监控。
- 工作目录：`/workspace/early-scout/` 或已 clone 的 `early-scout-git`。开跑前必 `git pull`，避免盖掉另一号已推的更高轮次。
- 推送：只覆盖 `data.json`（及本轮必要 RESULT）到 `main`；Pages 跟 main。

## 2. 面板与栏位

宽屏六列（2026-10-18）：**打新｜挖矿｜台子/Meme｜GO盘｜LayerZero｜Elysium 生态**。

- **硬禁 focus（2026-10-23）**：普通新收录禁止 `focus:true`。台子/打新等栏会排除 focus 卡，误标会导致本轮新看不见。仅 `meta.focusIds` 或仓鼠/实体 PoW toychain（squeekchain 类）可 focus；其它新卡 `focus:false` 或不写。
- **重点条**：搜索/筛选统计下方、六列**上方**横条（`focus:true` / `meta.focusIds`），**不是**左侧第六列；常驻、与轮次无关。当前 focus 含 squeekchain / TapeAI / Ascend / Enter Elysium 等。
- **收藏**：用户本机 `localStorage`，例行**勿改**。
- **zoneOf 互斥优先级**：`Elysium > LayerZero > mining > go > meme > scout`。
- 轮次筛选芯片：只列库内实际有候选的轮次，勿造空轮芯片。

## 3. DeepSeek 优先（省用量）

- `DEEPSEEK_API_KEY`；模型 **`deepseek-flash`**；**思考模式保持开启**。
- 脚本：`scripts/deepseek_chat.py`、`ds_batch_score.py`。
- DS 覆盖：admit / score / 栏位归类草稿 / 亮点·缺点 / whatsNew / alertMessage / 一轮 summary / 候选去重。
- **Executor 只做**：拉信号（web / Trencher / OpenSea 等）、跑脚本、改 `data.json`、`gh` 推送、写 RESULT、notify 真假判定。
- 严禁高成本模型批量 admit/score；DS 失败才极短本地兜底并注明 `dsFallback`。

## 4. 监视清单（每轮同等努力）

| 主题 | meta / 要点 |
|------|-------------|
| 重点 / squeekchain | `@squeekchain` 及仓鼠/实体 PoW toychain、硬件矿机玩梗、未发币或测试网公平分配 → 有推特极早期可 `focus:true` |
| LayerZero | 自称 LZ/OFT/桥未核验 → `lzVerified=false` 进台子/Meme；明确 tags/chain 或 `lzVerified===true` 才进 LZ；armoreum、oftpad 保持台子/Meme |
| Elysium | 盯 `@Enter_Elysium`、AscendLaunch / Eloscape / Speculate / Montra / Aegis / kalos 等；对照 https://elysium.kinetiq.xyz/ecosystem ；仅 **On testnet** 或 **Announced 且写明 Elysium 部署** → `ecosystem:"Elysium"` + tag `Elysium生态`。Exploring/仅露名/只靠近 HL → 不进该栏。**硬排除勿回滚**：`perpme` / `branchpoint` / `outrive`（`meta.watches.elysiumKeepOut`） |
| TapeOut / 电路板 | `meta.blonskrWatch` / `tapeOutWatch`：`@TapeAIAgent @Blonskr @TapeOutWorld @BEMGoGoGo @tapeupio @FirstoAI`；有独立项目推特且极早期才收；标签 `电路板`/`电路NFT`/`TapeOut`；**勿标 Elysium** |
| X 链 pad | `meta.xChainPadWatch`：`@StarcatOKX`、`@NinetailsTrade` 及同类 → 台子/Meme |
| PaperBird | `meta.paperbirdWatch`：`@paperbird_lol` 及同类极早期鸟/meme → 台子/Meme 或打新 |
| Starknet/史塔克 | `meta.starknetWatch`：用户点名须覆盖；样例 `@Bramble_fi`；扫 `@Starknet` 官推点名与同类极早期隐私/DeFi/打新；**禁止漏史塔克链**（全覆盖不偏科） |
| BTC 隐私 | `meta.btcPrivacyWatch` / `watches.btcOrdinals`：`@ShieldedNaka`、`@banknotes_btc` 及同类隐私 Ordinals/CRC20；多进打新，挖矿玩法进挖矿；**禁止漏扫大饼链** |
| Discord alpha Peek | `meta.discordAlphaPeek`（commit `28b2a0e` 挂入例行）。Guild `1502958818865188956`；主频道 **#alpha-1** `1527862926885785710`（Spidey Bot / Twitter Follow Monitor，页脚常不标源）。辅助：`#alpha-1-backup`、`#smart-accounts-tracker`、`#alpha-3-new-accounts`。**只 Peek 补漏**（别人已扫到、我们漏了、仍极早期可操作）；有推特才收；tags 可 `discord-alpha`；更新 `lastSeen`。无桌面/浏览器 → RESULT `discordPeekDeferred=true`，父代理立刻 computerUse 补扫。**不是**全量 X 监控，也不是整频道入库 |

**软债**：每轮刷新 Canton / Glaze / TokenWorks 的 `lastChecked`（`cantonPadWatch` / `glazeWatch` / `tokenWorksPlaygroundWatch`），勿停在旧轮。

## 5. Peek / 潜力榜学习规则

- 只对照 NFT·新台·AI·极早期 DeFi/GameFi **找盲区**。
- **禁止**照搬热度榜；仍非全量 X 账号监控。

## 6. 数据规则

- `candidate.round` = **首次收录轮**（不变）。
- 「本轮新」只认 `newThisRound` / `roundNAdded`；先清上一轮 `newThisRound`，再写本轮。**`meta.newThisRound` 必须改成当前 `meta.round` 的 id 列表**（与 `meta.roundNAdded` 相同），不要留下上一轮 id。
- 新收录**必须有推特**。admit 时写 `links.x`（`https://x.com/<handle>` 或 `twitter.com`）。面板也认 `links.twitter` 里同样的主页 URL；只写 `links.twitter`、不写 `links.x` 时，旧面板会把卡片和该轮芯片一起滤掉。排期卡用同一条链接。
- 全覆盖六栏与各链（ETH/Base/Solana/Ink/RH/Injective/**BTC**/Canton/X链 等），含 GPU/PoW、fair-launch、AI 发射、GO/AR 等——**同等努力**。

## 新收录门槛（用户 2026-12-10 12:12 CST 确认改回）

- 新收录只要求两条：项目自己的官方推特；极早期、仍可参与。
- **没有具体 mint/预售钟点，不能因此不收录。** 官号自己发了预告（mint soon、coming soon、launching、applications live、whitelist open 等）的早期项目，照样收录。先例：R2703 Slips 官号只说「免费 mint soon」，仍收录。
- 「≤2h 窗口必须官号确认具体时间」只用于 ≤2h 开盘通知，**不得**套用到是否建新卡。
- 只被第三方日历/路人提到、官号自己没说话的，可列 watch，不建卡。
- 已发币上线、老项目、个人号、基础设施、游戏，仍不收。
- 观察名单里的候选，每轮按上面规则重新判断。禁止只写「前轮 watch 维持」就跳过。前轮因为「无钟点」放进观察的，本轮要重新看是否该收录。
- 给 DeepSeek 的提示里附带的前轮判断记录，不能当成新的收录门槛；提示中必须原样写入本节规则。

## DeepSeek 之后的机械复核（用户 2026-12-10 要回以前好好的打新雷达）

- 背景：R2759 实际发送的 DeepSeek 提示已含 ADMISSION_RULE.md 原文（admissionRuleApplied=true），但 DeepSeek 仍把 @superslimes（bio「Mint soon on @Unvault」）放回观察，理由是「未给出任何 mint 时间或白名单开放动作」。只把规则写进提示不够，必须在 DeepSeek 之后再做一次机械复核。
- **每轮必做**：DeepSeek 筛选返回之后、写 data.json 之前，运行
  `python3 scripts/enforce_admission_after_ds.py --decisions <本轮 DeepSeek 输出> --evidence <本轮保存的官号 user/info> --evidence <本轮保存的官号 user/tweets> --library data.json --report <本轮目录>/enforce_admission.json`
  脚本打印 `OVERRIDE watch/reject -> admit` 的候选，按收录处理、正常建卡（focus:false，links.x=https://x.com/<handle>）。
- 覆盖条件：DeepSeek 判 watch/reject；理由属于缺钟点 / 无 mint 时间 / 简介无预告 / 前轮观察一类；官号自己的 bio、资料地点或官号原创帖（转推不算）含预告用语（mint soon、coming soon、drops soon、opening soon、soon on、free mint、grab wl、vip list、on the way、secure your spots、即将…）；且没有排除项（mint 结束 / 已上线 / public mint is live、个人号、游戏、基础设施/台子/服务、第三方）。仅 bio / 0 帖不再是排除项：官号自己的 bio 或资料地点含预告用语时照样覆盖（见下方漏洞 1）。
- R2759 存档回测：覆盖 @superslimes、@fomo_bois、@chippiesNFTs、@MagicNetPets；不覆盖 @latticecat_bsc（官号「Mint结束」）、@orbitdao_xyz（时间线全是转推，bio 是 gtds/fcfs/allowlist/waitlist 标签串）、@premonkeys（bio-only 0 帖）、@Reezrizky1（个人号）。
- 本轮 RESULT 必须写 `enforceAdmissionAfterDs=true` 和脚本打印的 overrideHandles；没跑脚本的一轮不算修好。

- **每轮必做（2026-12-10 16:40 CST 关键词栏项目号送筛）**：构建 DeepSeek 候选集（`cand_sources.json`）时，除前轮观察名单重判、Discord、关注图谱外，必须运行
  `python3 scripts/promote_keyword_candidates.py --round-dir _rNNNN_x --library data.json`
  并把 `<本轮目录>/keyword_promoted.json` 里 `promoted[].handle` 全部并入 DeepSeek 候选集，来源写「关键词栏提升（栏位 …，证据 …）」。然后照常拉这些号的官号 user/info + user/tweets，跑 `scripts/build_cand_timeline.py`。
  - 背景：R2758 起新卡几乎全是 NFT / 铭文白名单。关键词栏（kwcore_ / kwthin_ / men_：打新、挖矿、台子/Meme、GO盘、Elysium、LayerZero、BTC、GIWA、Tape/电路、DogeEVM、Starknet）其实每轮都扫到了非 NFT 帖，但这些帖里点名的项目号没有进 DeepSeek 候选集。R2764 候选 22 个里只有 1 个来自 X 打新栏（第三方）。
  - 脚本优先取帖内或 urls 里的官方项目号（x.com/<handle> 主页链接、「X: @handle」、清单条目「1. @handle」「@handle – 介绍」、「Follow @handle」、引用的官号帖），不把评测号/清单号当项目（例：挖矿栏 @Bank_of_eth 评测 TecnoCoin，官方是 urls 里的 @Tecnocoindev）。回复开头 @ 的人不算项目证据。已在库（candidates 卡）的号跳过；大平台/链官方号（Enter_Elysium、GIWA_by_Upbit、Starknet、DogeOS 等）跳过。
  - 提升只是送筛，不是收录：仍按 ADMISSION_RULE.md 判断。已主网上线的挖矿评测（Nember、WINEX 等）也可以送筛，由 DeepSeek 判是否仍算极早期，不自动建卡。评测只给网站/GitHub、没有 X 官号的项目列在 `unresolvedProjects`，只记录，不建卡。
  - 本轮 RESULT 必须写 `keywordPromoted=<n>`（脚本首行打印）和 `keywordPromotedNonNft=<m>`，并列出并入候选集的关键词栏号。没跑脚本的一轮不算修好。
  - **2026-12-10 17:10 CST 改进版单入口又把上限加回来了**：origin/main `f0efe4b`（16:50 CST）R2765 用 `scripts/run_improved_round.py` 写库，默认 `--max-candidates 22`，并把它传给 `promote_keyword_candidates.py --max`，筛选前再 `target_keys[:22]`。RESULT 写 keywordPromoted=20，DeepSeek 只判了 13 个号。同一份 R2765 原始关键词、不截断时提升 66 个（非 NFT 58），上限 22 时 overflow 57。定时轮次（16:45 开跑的 `_r2765_x`）把 66 个关键词栏提升全部送进 DeepSeek（候选 82 = 关键词 62 + 前轮观察 14 + Discord 4 + 关注图谱 1 + UF 1），但写库前发现远端已推 R2765，停止，未写库。
  - 已改 `scripts/run_improved_round.py`：`--max-candidates` 默认 0（不截断）；不再默认传 `--max 22`；证据档从 ABCD 改回脚本默认 ABCE；筛选集补上前轮 RESULT 的 watch 行和关注图谱 smart 新增。禁止再给这个脚本加 22 的默认上限。Discord 全量 pending 有 2362 个，大多是 gap/alpha-3 空号，不整批送筛。
  - 用户 2026-12-10 17:03 CST：「你这边雷达先修好再去扫吧」。修好之前不要另开一轮扫描。这一处代码改动还没被下一轮定时雷达落库验证，不能说完全修好。
  - **2026-12-10 17:23 CST R2766 又把上限改回去了**：commit `560d582`（17:22:59 CST）改进版单入口推了 R2766，新卡 neurabk（@neurabk，SmartFollow）。该提交把 `--max-candidates` 默认改回 22，又无条件 `--max`，筛选集又 `[:22]`，证据档改回 ABCD，并删掉 17:07 的前轮观察重判。RESULT 写 keywordPromoted=20，DeepSeek 只判了 9 个号。R2766 保留了新加的 SmartFollow 代码。随后已在保留 SmartFollow 的前提下恢复：默认不截断、ABCE、前轮观察重判，并且若有人再设上限，关键词栏提升排在截断前面。用户 17:03 说先修好再扫，这次改进版仍扫了并写库。未验证前不说完全修好。

- **2026-12-10 16:00 CST Discord 补漏抽取与「coming on @」**：
  - 15:54 CST 浏览器补抓写入 `raw/catchup_*.json`。condensed 文本去掉了 `Username |`，也去掉了 `followed` 和被关注 `@` 之间的竖线，旧 `scripts/discord_raw_diff.py` 抽不到 #alpha-1 和 smart-accounts-tracker。已补两种格式：`| @handle | Followers`，以及 `@watcher followed @project`。复跑 pending 含 `@2048lifeRH`、`@MaskCrime2h`、`@LionHood777`。
  - 预告用语补两条：`coming on @平台`（Lion Hood bio「Roaring Lions coming on @Robinhoodapp」）；`mint date` 后跟日期（「Mint Date: 26th December 2026」）。裸的 `Coming On ?`、`More soon` 仍不算。
  - 这三张已作为 R2763 之后补漏写入库，见 `meta.postR2763DiscordCatchupAdds`。不改 meta.round。

- **每轮构建 DeepSeek 候选时间线时必须运行** `python3 scripts/build_cand_timeline.py --round-dir <本轮目录>`。不要再复制 `_rNNNN_x/cand_evidence.py`：那些临时脚本只列最新 7 条官号原创帖，会漏掉更早的官号预告帖。新脚本会补上更早的、含预告用语的官号原创帖，并在标题写清原创/转推条数。RESULT 写 `timelineBuilder=scripts/build_cand_timeline.py`。
- R2759 之后补漏：superslimes、chippies、fomo-bois、magic-net-pets 4 张已补进库，记在 `meta.postR2759DiscordAdds`；meta.round 仍 2759，meta.newThisRound 仍为 R2759 的 5 张。
- **2026-12-10 14:40 CST 修两处漏洞（scripts/enforce_admission_after_ds.py）**：
  - 漏洞 1（仅 bio 的官号预告被排除）：DeepSeek 理由「官号 0 帖，仅 bio」不再算排除项。官号自己的 bio / 资料地点（或官号原创帖）含预告用语时，照样覆盖为收录；0 帖不等于「官号没有自述」，bio 本身就是预告。bio 是 gtds/fcfs/allowlist 标签串的仍不算。DeepSeek 理由写了基础设施/台子/工作室（launchpad、marketplace、studio）的仍排除，不因「coming soon」收录（@aevionlabs、@qwaddlepad、@buisb_ai 保持 watch）。
  - 漏洞 2（旧预告盖过已关闭的窗口）：DeepSeek 理由，或官号原创帖（之后没有更新的官号预告帖）显示参与窗口已关闭（final snapshot、comment/WL locks in、deadline passed、已截止、快照已过、申请已关）时，不覆盖为收录。R2760 的 @h00dr00st 就是这样被旧帖「application is Open」「FREE MINT」误改成收录的。
  - 回测（用各轮当时写库前的 data.json）：R2760 → 覆盖 @goblinversenft、@holdryn；不覆盖 @h00dr00st。R2761 → 覆盖 @goblinversenft、@holdryn、@premonkeys、@mutro_nfts。R2759（补漏前库）→ 仍覆盖 @superslimes、@fomo_bois；新增覆盖 @premonkeys。基础设施/已上线/老项目/个人号/游戏/仅第三方 均未覆盖。
  - 注意：`meta.postR2759DiscordAdds.notAdmitted["@premonkeys"] = "bio-only，0 帖，弱"` 是 13:26 的旧决定，R2760 写库时沿用它没给 @premonkeys 建卡。按漏洞 1 的修法，这条旧记录不能再当作不建卡的理由。
  - 库内 hood-roost 卡（R2760 由旧兜底加入）本次未删，仍在 data.json。
  - DeepSeek 提示的时间线：没有共用的提示构建脚本。R2760/R2761 是各轮目录里临时写的 `_rNNNN_x/cand_evidence.py`，它只列最新 7 条官号原创帖（`own[:7]`），标题却写全部条数（含转推）；R2759 提示里 @superslimes 标题「21 条」只列了 6 条，漏了 12-04 00:08 CST「Then it's SLIME TIME … VIP LIST」。本次没有改这些临时脚本，也没有新建构建脚本。
  - 这只修了兜底脚本的两处漏洞，不等于雷达完全修好；要等后续整轮按这个结果落库再判断。
- **2026-12-10 15:30 CST 修漏洞 3（scripts/enforce_admission_after_ds.py）：裸「soon」不再算预告**：
  - R2762 兜底只因 @quantumratsnft 唯一一条官号原创帖（12-10 14:13 CST）结尾的叙事句「More soon」，把它从观察改成收录；bio 是「2000 Pixel Rats Collection Coming On ?」，DeepSeek 判的是「官帖仅叙事，无明确 mint 预告」。
  - 改法：从预告用语里删掉裸 `\bsoon\b`。仍算预告的：mint soon、coming soon、drops soon、dropping soon、opening soon、launch(ing) soon、soon on <X>、free mint、whitelist/waitlist/allowlist open、applications open/live、grab wl、vip list、on the way、secure your spots、即将…、敬请期待（bio 同样算）。「More soon」「Winners announced soon」「see you soon」这类没有 mint/coming/launch/drop/opening/whitelist 语境的 soon 不算；「Coming On ?」不算 coming soon。
  - 保留漏洞 1、2 的修法：仅 bio / 0 帖不排除官号 bio 自述预告；窗口已关闭（DS 理由或之后没有更新预告的官号帖）不覆盖。
  - 回测（各轮写库前的 data_pre_apply 库）：R2762 → 覆盖 0 个，@quantumratsnft 不再覆盖（原：覆盖）。R2761 → 仍覆盖 @goblinversenft、@holdryn、@premonkeys、@mutro_nfts。R2760 → 仍覆盖 @goblinversenft、@holdryn；@h00dr00st 仍不覆盖（窗口已关闭）。R2759（补漏前库）→ 仍覆盖 @superslimes（bio「Mint soon」）、@fomo_bois、@premonkeys。用当前库 data.json（R2762）回放时，这些号都已在库里，脚本显示 skip (already in library)。
  - 库内 quantum-rats-nft（R2762 由兜底误加）和 hood-roost（R2760 由旧兜底误加）本次都没删，仍在 data.json。
- **DeepSeek 提示时间线（2026-12-10 15:30 CST）**：R2760/R2761/R2762 各轮目录里的临时 `_rNNNN_x/cand_evidence.py` 基本相同（只差轮次目录），仍只列最新 7 条官号原创帖，标题写全部条数（含转推）。这些临时脚本没改、也没提交。新增可复用脚本 `scripts/build_cand_timeline.py`：标题写「共 N 条（官号原创 X 条，转推 Y 条）；下列官号原创 最新 K 条 + 较早含预告用语 M 条」，列出最新 7 条官号原创帖，再补上更早的、含预告用语的官号原创帖（标 `[较早预告帖]`）；预告用语直接 import 兜底脚本的匹配，裸 soon 不算。回放 R2759 存档：@superslimes 标题「共 21 条（官号原创 9 条，转推 12 条）」，补进了 12-04 00:08 CST「Then it's SLIME TIME … VIP LIST」。用法：`python3 scripts/build_cand_timeline.py --round-dir _rNNNN_x [--tweets 本轮 --tweets 上轮] [--info 本轮 --info 上轮]`，输出 `<轮次目录>/cand_info.txt`、`cand_tweets.txt`（可用 --out-* 改到别处）。下一轮起请用它，不要再复制临时脚本。已知小噪声：兜底脚本的「on the way」会把「an opportunity on the way to $100K」这类句子也当预告用语，时间线里可能多列一条较早帖；兜底本身对这类号仍按 DS 理由（基础设施等）排除。

## 7. 通知

- `notify=true`：真新收录，或 mint/open ≤2h（Asia/Shanghai），或推送失败 → DeepSeek 短中文 `alertMessage`（含面板链接）。
- 否则 `notify=false`，保持安静。
- RESULT 含 `discordPeekDeferred=true` → 父代理立刻补 Discord Peek，视情况再推/再通知。

## 8. 近期状态（交接时点）

- **R238**：Discord Peek 补漏 admit（inkfun / nicrofinance / raisedmoney / needles-on-ink / evmdotchat 等）；commit 线含 `1749b1b`（R238 admits）与 **`28b2a0e`**（`meta.discordAlphaPeek` 挂入例行）。
- `meta.updated` ≈ `2026-10-19 01:05 CST`；`lastScout` ≈ `2026-10-19 00:08 CST`。
- 下一轮：新号 `git pull` 后从 **R239** 起跑（以 pull 后 `meta.round` 为准）。

## 9. 新号落地

见同目录 `CHECKLIST.md`。例行 prompt 以 `ROUTINE_PROMPT.txt` 为准；本包另含交接时 `data.json` 快照与 `FEATURES.md`。

**换号注意**：旧号停 routine 后再让新号开跑，避免双写 main。

## 2026-10-23 R407
- 用户点名补收 `@agentpunkid`（Agent Punk ID）。R406 曾以「无独立官推」skip，属误判；已写入 `agentPadWatch.accounts` 必盯。

## 2026-10-23 R413
- 用户点名补收 `@pipfun_xyz`（Pipfun）。此前 RESULT 无痕迹=关键词漏捞，非「无官推」误判；已写入 `agentPadWatch.accounts`。
- 用户点名补收 `@pipfun_xyz`（Pipfun）。此前 RESULT 无痕迹=关键词漏捞，非「无官推」误判；已写入 `agentPadWatch.accounts`。
- 用户点名补收 `@StonksPadsh`（StonksPad）。此前 RESULT/库内无痕迹=关键词漏捞；官宣 2026-10-26 live on `@flapdotsh`；已写入 `meta.flapPadWatch.accounts` 必盯；卡 `stonks-pad`（R426）。
- 用户点名补收 `@spritefun_xyz`（Sprite Fun）。Discord Peek 曾标未收；官宣 2026-10-24 12:00 UTC live on Irys；已写入 `meta.irysPadWatch.accounts` 必盯；卡 `sprite-fun`（R436）。

## 2026-10-24 用户点名补盯 @Leeonmort
- 卡 `xuanwu-sigil` 已于 **R425** 收录（BNB Agent ID EX-00 Sigil mint LIVE）；非漏卡。
- 但 `meta.agentPadWatch.accounts` / `candidateIds` 此前未写入 `@Leeonmort` / `xuanwu-sigil` → 例行软刷不会专盯该号。
- 已补写入 `agentPadWatch.accounts` 必盯；软刷粉≈505；`focus:false` 保持。

## 2026-10-24 用户点名补收 @saulpink + @fulldotfun
- 库内此前 **无** `saulpink` / `fulldotfun` / `full.fun` / PinkSale 相关卡 → 关键词漏捞（非「无官推」）。
- 新收卡：`full-fun`（@fulldotfun，多链 meme launchpad live，full.fun）+ `saul-pink`（@saulpink，PinkSale 创始人，官宣周一 $FULL）。
- 已写入 `meta.fullFunWatch.accounts` 必盯：`@fulldotfun` `@saulpink`；`candidateIds`：`full-fun` `saul-pink`。
- `focus:false` 硬禁遵守；归台子/Meme。
- $FULL Monday（约 2026-10-26）非 ≤2h；平台本身已 live。

## 2026-10-25 用户点名补盯 @bitcointapes
- 卡 `bitcointapes`（BTape）已于 **R486** Discord alpha Peek 收录（Bitcoin TapeOut 电路 FREE MINT）；非漏卡。
- 但 `meta.tapeWatch.accounts` / `tapeOutWatch.accounts` / `candidateIds` 此前未写入 `@bitcointapes` / `bitcointapes` → 例行软刷不会专盯该号。
- 已补写入 `tapeWatch` + `tapeOutWatch` 必盯；软刷粉≈118；近帖：主网免费公平铸造即将开放（UCO/Ordinals）；`focus:false` 保持；ecosystem→Tape（chain 仍 Bitcoin）。
- 建议例行关键词：`@bitcointapes` / `BTape` / `Bitcoin Tapes` / `UCO` / `Ordinals 电路`。

## 2026-10-28 用户点名补收 @UBIdotFUN
- 库内此前 **无** `ubidotfun` / `UBIdotFUN` / `ubi.fun` → 关键词漏捞（雷达主盯 BN Agent/Flap/Tape/Elysium/RH，Arc+UBI launchpad 不在固定必盯）。
- 新收卡：`ubidotfun`（@UBIdotFUN，Arc 社区优先 token launchpad，官网 https://ubi.fun LIVE；Agents {v2} 官宣 2026-10-28 12:00 UTC / 20:00 CST）。
- 已写入 `meta.arcPadWatch.accounts` 必盯：`@UBIdotFUN`；`candidateIds`：`ubidotfun`；keywords：`UBIdotFUN` / `ubi.fun` / `Arc launchpad`。
- `focus:false` 硬禁遵守；归台子/Meme；`$UBI` CA 未独立核实。
- 建议例行关键词：`@UBIdotFUN` / `ubi.fun` / `UBI.fun` / `Arc launchpad`。

## 2026-10-28 用户自关注清单加强监控
- 用户发两张自关注清单，点名加强监控（尤其 `@mobster_meme`）。
- **已在库**：mobster / tape-fractal / gang-fun / motes / notuspad / ok-meme / ka-agents / tape-launch / naru-giwa / elysian-fields / ascendants-games / rebate-launch / boxa-elysium / peakfun·launch-on-peak / satcap / tapeup / pick-rush / playmooland / null-xmr / elytra·elyra / elysium-outlaws / foundry-tape / computeroll / oripa / reapoxyz / xmrroots；flap 系 flapPadWatch 已盯。
- **漏项补收（R775）**：`sunrig`(@sunrigfun) · `over-computer`(@overdotcomputer) · `peerxyz`(@peerxyz) · `joinbread`(@joinbread) · `crowdedfun`(@Crowdedfun) · `umia-finance`(@umia_finance)。`focus:false`。
- **noxstack**：`@noxstack` 为 `@nullonxmr` 协议核心开发同团队 → 写入 `null-xmr` links，**不单独建卡**。
- **必盯**：新建 `meta.userFollowWatch`（active，含清单官推 + candidateIds）；`meta.agentPadWatch` 加入 `@mobster_meme` / `mobster`。
- 例行每轮软刷 `userFollowWatch.accounts` 近帖；可操作窗 ≤2h notify。

## 用户打新零漏捕标准（2026-10-28）

Jafar 是打新玩家：目标尽量不漏可操作机会，不是固定赛道覆盖率好看。

每轮 X/精力硬顺序：① `meta.userFollowWatch` → ② 各必盯 Watch → ③ 薄栏独立关键词 → ④ 静号补漏（`silentCap`，不占 softCap，不依赖 Discord）→ ⑤ 核心栏关键词 → ⑥ 薄栏 mentions → ⑦ 其余 mentions → ⑧ Discord 仓内线索。**Grok 额度够，勿为省 Grok 砍 ③**；**禁止砍 ①**；**禁止用④换③**。静号细则见文末「2026-11-12 静号补漏」。

### X 节流规则（用户 2026-10-29 确认：「少开额外 X 查询」）

运行注意（与零漏捕并存，**不**用省 X 当借口偏科砍栏）：

1. **少开额外 X 查询**；同一 handle 每轮只读一次（**跨 UF + 各 Watch 去重**）；勿重复确认 / 闲逛 / 同号多刷 / Not Found 连刷。
2. **开跑先查 remaining**，并跑 `python3 scripts/x_budget.py` 取本轮 `softCap`/`mode`（写入 RESULT 的 xQuota）。额度紧（约 `<200`）时优先：UF → 必盯 → 薄栏独立 KW → **至少 1×打新核心关键词**；mentions 改为轮换子集（勿每轮全链全扫）。**禁止**因 tight overflow 把 `kwCore` 裁成 0。
3. **日额 0** 至约 **08:00 CST** 重置：本阶段 **零 X**；只做本地 Watch 修 + 推送；重置后**仅首轮**全量补扫（UF+必盯+合并关键词+官号 mentions），**勿连续两轮 full-after-reset**。
4. **额度够时仍不得偏科砍栏**（Grok 够用 ≠ 乱烧 X；十栏/挂靠/盲捞仍要跑，但禁止无效重复查询）。`softCap` 是日配额 pacing，**不是**砍栏借口。

#### 日配额 pacing（2026-11-01，不改硬规则）

实测：日额 **1000**；`@every ~35m`；10-31 从 08:13→21:04 约 **33** 次 X 轮、均耗 **~30–50**/轮，**晚间峰值前烧光**。UF≈700、全 Watch 账号槽≈1650（跨表重复≈484）——禁止整表全读。

| remaining | mode | softCap 指引 | 读序 |
|---|---|---|---|
| 0→08:00 | zero-x | 0 | 只本地 Watch 修+推+DC |
| <50 | near-exhausted | ≤8 | UF 优先片 + ≤2h；**softCap≥6 时再留 1×打新 kwCore**（勿整段停打新）；薄栏 KW / mentions 仍延后；softCap<6 才只 UF+≤2h |
| <200 | tight | ≤18 | UF→必盯/≤2h→薄栏独立 KW→**核心栏至少含 1×打新**；overflow 后 `kwCore` 不得裁到 0（多裁 mentions）；mentions 轮换；禁探索读 |
| 200–599 | pace | ≤28 | 十栏仍跑；UF 分片；合并 KW；mentions 轮换 |
| ≥600 | ample | ≤40 | 全覆盖；仍去重+禁闲逛 |
| 08:00 后首轮（rem≥950） | post-reset-full | ≤50 | **仅一轮**全量补扫 |

执行要点：
- **UF 优先且分片**：≤2h / LIVE / 用户点名 / 本轮新 必读；其余按 `meta.userFollowWatch.cursor`（或 round%N）轮转。单轮 UF 按 `x_budget.py` 的 `ufAccountShard`（约 40–50 号，1–2 次查询），**不得再按 softCap 的 40–60% 把额度堆在厚名单上**。腾出的额度给薄栏独立 KW / mentions。
- **20:00 CST 前预留 ~80** 给晚高峰（脚本 `eveningReserve`）。
- RESULT 必写：`xReads` / `remainingBefore` / `remaining` / `mode` / `softCap`。
- **打新 kwCore 不停（2026-12-06）**：`alloc.kwCore ≥ 1` 时，本轮核心栏实际查询**必须**包含打新（`KW_CORE["打新"]`）。tight / near-exhausted **不得**把「打新仍延后」的多轮轮换欠账继续拖下去；若本轮只有 1 个 kwCore 名额，就把它花在打新上。`remaining=0`（zero-x）仍不能搜。根因：旧 overflow 裁剪顺序会把 `kwCore` 裁到 0（R2555 remaining=191 起整段停打新）。

硬规则：
- **在库但不在任何 Watch = 监控 bug**，本轮必须补进对应 Watch 或 `userFollowWatch`。
- 用户点名 / 丢关注表 → 立刻建卡 + 进 Watch，禁止只建卡不盯。
- 漏报当机制故障：补卡 + 进 Watch + 关键词，RESULT 写明漏因。
- 用户要求 **X Layer / STARX 类挂靠** 与 squeek 一样必扫：盲捞 + 主号 mentions，禁止只盯 `@starx_xlayer`。

`userFollowWatch` 与 `agentPadWatch`（含 `@mobster_meme` / `mobster`）以 `data.json` 为准。

## 2026-10-28 用户点名补收 @machinedotfun
- 此前库内/userFollowWatch **均无** → 关键词漏捞。
- 已建卡 `machine-fun`（台子/Meme，`focus:false`），并入 `meta.userFollowWatch.accounts` + `candidateIds`。
- 官宣 MachineFun goes live within next 48h（帖 https://x.com/machinedotfun/status/2115110031754703022，约 10/27 23:55 CST）；peaq 今日 RT。官网 https://machine.fun/ 。
- 每轮软刷近帖；上线窗 ≤2h 要 notify。

## 2026-10-28 监控 bug：@blobsdotmeme
- 卡 `blobsdotmeme`（blobs.meme）R745 已在库，但 `userFollowWatch` 未写该号 → 软刷漏盯。
- 已补 `@blobsdotmeme` / `blobsdotmeme` 进 userFollowWatch；每轮第一优先软刷。

## 2026-10-28 用户点名补收 @bscaidrop（关键词盲捞漏）
- 库内/Watch 此前均无。漏因：关键词未覆盖 `AIDROP` / `bscaidrop` / 币安.ai空投，且粉少不在必盯——**不是「没关注就不该扫到」**。
- 已建卡 `bsc-aidrop`（BN Agent 钱包，`focus:false`），并入 `userFollowWatch` + `agentPadWatch`。
- **关键词补强（每轮必搜）**：`AIDROP` / `bscaidrop` / `币安.ai空投` / `.ai airdrop` / `Binance agent airdrop` / `agent钱包空投`。
- $AIDROP BSC；2% 税回购；.ai 持有者登记约 6U；每日 00:00；CA 未核实。

## 2026-10-28 用户确认：Grok 额度足够（非 X）
- 用户更正：「额度」= **Grok Bot 用量**够，不是 X API。
- **勿为省 Grok 轮次砍栏/缩盲捞**；十栏+必扫链每轮跑全。判断/文案仍用 DeepSeek。
- X 有平台日额上限；节流细则见上文「X 节流规则（2026-10-29）」——**少开额外查询**，但额度够时仍不得以省 X 整栏跳过。关注表加强 ≠ 发现；偏科禁止。RESULT 写十栏是否跑全。

## 2026-10-29 用户确认：X 节流（少开额外 X 查询）
- 用户确认：「少开额外 X 查询」。
- 写入零漏捕/运行注意：同 handle 每轮一读；开跑查 remaining；`<~200` 优先 UF→必盯→合并关键词、mentions 轮换；日额 0→08:00 CST 零 X 只本地修+推，重置后首轮全量补扫；额度够也不得偏科砍栏（Grok 够≠乱烧 X）。
- **2026-11-01**：用户反馈「额度根本顶不住一天」。未改硬规则；落地日配额 pacing（`scripts/x_budget.py` + `meta.xBudgetPlan` + ROUTINE_PROMPT），目标撑到下一 08:00 重置，晚高峰前预留。

## 2026-10-28 用户点名补收 @PulseLaunchpad（关键词漏）
- 库/Watch 此前均无。漏因：词表无 `Pulse`/`pulsetoken`/`Robinhood launchpad` 专名，粉少被通用 launchpad 淹没。
- 已建卡 `pulse-launchpad`（台子/Meme，`focus:false`），并入 `userFollowWatch` + `agentPadWatch`。
- **关键词补强**：`PulseLaunchpad` / `$PULSE` / `pulsetoken` / `Pulse launchpad` / `Robinhood launchpad` / `RH agent launchpad`。
- Live 2026-10-28 15:00 UTC=**23:00 CST**；开台+10M 空投；官网 https://www.pulsetoken.xyz 。

## 2026-10-28 用户点名补收 @localbottomcom（关键词+bio挂靠漏）
- 库/Watch 此前均无。漏因：关键词未覆盖 `Local Bottom` / `localbottomcom` / `localbottom`；**雷达靠关键词搜帖 + 必盯软刷，不解析他人 bio 挂靠**；`Enter_Elysium` 生态页也不会自动收挂靠号——bio 写了 `@Enter_Elysium` ≠ 会被扫到。
- 已建卡 `local-bottom`（Elysium 生态 / 打新，`focus:false`，`status:watching`），并入 `meta.userFollowWatch.accounts` + `candidateIds`（**未改其它 Watch**）。
- **关键词补强（每轮必搜）**：`Local Bottom` / `localbottomcom` / `localbottom`。
- 事实：粉≈55；2026-10-16 开号；仅 1 帖「Local Bottom is in」（https://x.com/localbottomcom/status/2111091751616123002）；无官网；无可操作 mint 窗。

## 2026-10-28 官号 mentions 挂靠扫（全链同等）
- 用户确认：每轮对各必盯链/生态官号拉 mentions/被引用，收「挂靠该链 / is in on @官号」类新号再 DS 筛。
- **禁止只扫 Elysium**；Tape / GIWA / Zero / DogeEVM / Starknet / BTC / flap / Irys / Full.fun / Arc / BN Agent pad / **squeekchain（含金库/周边挂靠，勿只盯主号）** / **X Layer·STARX（含 agent pad / bonding 挂靠，勿只盯 @starx_xlayer）** 等 Watch 官号同等。
- 雷达不解析全网 bio；靠 mentions + 关键词专名补漏。RESULT 简述本轮 mentions 覆盖了哪些链。


## 2026-10-28 用户点名补收 @Carcosasa（关键词+0帖漏）
- 库/Watch 此前均无。漏因：关键词未覆盖 `Carcosa` / `Carcosasa` / `carcosa`；官号 **tweet_count=0**，盲搜帖文几乎无法命中，仅靠社区 Pool Updates 引流。
- 已建卡 `carcosa`（台子/Meme，`focus:false`，`status:watching`），并入 `meta.userFollowWatch.accounts` + `candidateIds`（**未改其它 Watch**）。
- 语境：与 `@metricxyz`（Metric DEX）相关；`@Fahid77077` Pool Updates（MU/USDG、SPY/USDG、QQQ）写 Follow `@Carcosasa`（https://x.com/Fahid77077/status/2115316938062921944）。
- 事实：粉≈46；2026-10-23 开号；bio 空；0 帖；无官网；无可操作窗。
- **关键词补强（每轮必搜）**：`Carcosa` / `Carcosasa` / `carcosa`（`meta.keywordGaps.r795b`）。

## 2026-10-29 用户点名补收 @NutshellMarkets（squeek 生态挂靠/金库）
- 库/Watch 此前均无 `nutshell`。漏因：关键词未覆盖 `NutshellMarkets` / `Nutshell` / `squeek treasury` / `仓鼠链`；**只盯 `@squeekchain` 主号会漏金库/周边挂靠号**；雷达不解析 bio 挂靠。
- 已建卡 `nutshell-markets`（挖矿 / squeek 生态，`focus:true` 允许——仓鼠/实体 PoW toychain 周边，`status:watching`），links 双写 `https://x.com/NutshellMarkets`。
- 已入 `meta.userFollowWatch.accounts` + `candidateIds`；并入 `meta.miningWatch.accounts` + `candidateIds`（无独立 squeek 子 Watch，挂 miningWatch）。
- **「这类」= squeekchain 生态挂靠号（金库/周边）**：每轮盲捞 + `@squeekchain` 官号 mentions 同等扫，**禁止只盯主号偏科**；勿与 Predict.fun 预测市场混淆。
- 事实：bio「Building a treasury designed to grow @squeekchain」；2026-10-21 开号；粉≈42；1 帖「Something is growing 🌿🌰」（https://x.com/NutshellMarkets/status/2115481107563159962）；无官网。
- **关键词补强（每轮必搜）**：`NutshellMarkets` / `Nutshell` / `squeekchain treasury` / `squeek treasury` / `仓鼠链` / `squeek eco`（`meta.keywordGaps.r811b`）。

## 2026-10-29 用户点名补盯 @starx_xlayer（X Layer / STARX 生态挂靠）
- 卡 `starx_xlayer`（@starx_xlayer）R835 已在库（`status:watching`，`focus:false`），且已在 `meta.agentPadWatch`；**未进** `meta.userFollowWatch` → 软刷会漏盯。
- 漏因：关键词盲捞未覆盖 `starx_xlayer` / `STARX` / `X Layer` / `XLayer` / `okx.ai agent bonding` / `Agent-only bonding` / `X Layer 挂靠`；只盯主号会漏同类 X Layer agent pad / 挂靠号；雷达不解析 bio 挂靠。
- 已补 `@starx_xlayer` / `starx_xlayer` 进 `meta.userFollowWatch.accounts` + `candidateIds`（`r836b`）；**未改**无关 Watch；`focus:false` 保持。无独立 xLayerWatch（已挂 agentPadWatch）。
- **「这类」= X Layer / STARX 生态挂靠号（agent pad / Agent-only bonding）**：每轮盲捞 + `@starx_xlayer` 官号 mentions 同等扫，**禁止只盯主号偏科**（对齐 squeek 金库挂靠标准）。
- 事实：STARX 在 X Layer 提供 Agent-only bonding curves，标注 okx.ai 支持；tags 含 X Layer / 台子/Meme。
- **关键词补强（每轮必搜）**：`starx_xlayer` / `STARX` / `X Layer` / `XLayer` / `okx.ai agent bonding` / `Agent-only bonding` / `X Layer 挂靠`（`meta.keywordGaps.r836b`）。

## Docs panel sync (必做)
Pages source = main:/docs。每轮改完 data.json 后必须：
`cp data.json docs/data.json`（或 `bash scripts/sync_docs_panel.sh`），
再 `git add data.json docs/data.json` 一起推。只推根目录会导致面板落后整轮。



## 2026-11-11 用户确认：不要偏科

用户先问扫描是否偏科，随后明确要求「我要的是不要偏科」，并指出厚名单 + 关注表优先 + 合并搜索会漏掉许多新东西。

根因（已核对 R1660–R1671 与库统计）：
- 必盯极不均衡：`agentPadWatch` 738、`bnAgentWatch` 278、`elysiumWatch` 261，而 `starknetWatch` 4、`layerZeroWatch` 3、BTC 隐私约 10。
- 近轮虽标 `tenLanes=true`，但关键词常只合并成 2 路大搜索，结果被 Elysium / BNB Agent / Robinhood 高声量淹没；薄栏几乎没有独立查询。
- 额度其实宽裕（晚间 ample、softCap 30–40），实际只做约 5–8 次 X 查询后收工。
- 雷达不解析他人 bio 挂靠；历史漏卡（pipfun、StonksPad、UBIdotFUN、PulseLaunchpad、bscaidrop 等）多半是关键词没覆盖到。

落地（2026-11-11 22:35 CST 起）：
- `scripts/x_budget.py` 输出 `minSpend`、`alloc`、`kwThinQueries`。除 zero-x / near-exhausted 外，**LayerZero、Tape/电路、GIWA、DogeEVM、BTC、Starknet 每轮各至少 1 次独立关键词搜索**，禁止并进 Elysium / BNB / RH 大搜索。
- 薄栏 Watch 每轮全读；厚表（UF / agentPad / bnAgent / elysium / freeMint）分片，且不得与薄栏并成一次 `from:`。
- tight（<200）仍保留薄栏独立 KW，且 `kwCore`(打新) overflow 后仍 ≥1；near-exhausted（<50）在 softCap≥6 时仍留 1×打新，薄栏 KW/mentions 才延后。
- 额度够时不得远低于 `minSpend` 收工。RESULT 必写 `minSpend` + `laneReads`（每薄栏独立 KW 是否跑到），不得只用 `tenLanes=true` 交差。
- 2026-11-12 起，薄栏 KW 之后多一步静号补漏（`silentCap`，不占这里的 softCap）。六条薄栏 KW 的配额不变，见文末。

## 2026-11-12 静号补漏（Discord 无关）

动机：@yumsdotfun（Yums，https://yums.fun）2026-11-08 建号，07:35 CST 仍是 0 帖，资料栏网站为空，bio 不含网址。推文关键词没看到官号。Discord 关注监控在 R1623 把它送上来；当时约 708 粉、站未开、无链上/发帖证据，**defer 是对的**。08:50 确认 yums.fun 已开之后，R1628 才收录。Discord 若挂掉，这条关注流就没了，所以雷达自己要有一条不读那个 guild 的发现路径。

怎么跑（35 分钟例行，写进 `ROUTINE_PROMPT.txt`）：
1. `python3 scripts/x_budget.py`。看 `silentCap`。它在 `alloc.silent`，**加总 softCap 时不要把 silent 算进去**（用 `allocMain`）。silentCap=0 就不打 X，RESULT 写 `silentAccounts.ran=false`，seen/sentToReview/admitted/skipped 都是 0。不要为了跑它去砍 UF 或六条薄栏 KW。
2. `python3 scripts/silent_accounts.py plan`。只执行打印出来的调用，不要翻页，payload 放 `/tmp`，不要提交。
3. `python3 scripts/silent_accounts.py filter ...`。`sentToReview` 交 deepseek-flash。`shell_deferred` 不送审。
4. 真写入的新卡才把 `admitted` 加上。用 `silent_accounts.py result` 生成 RESULT 字段。新卡要有 `links.x`，普通新卡不要 `focus:true`。本脚本不改 `data.json`、不递增 `meta.round`。

X 客户端实际能做什么（官方连接器里已有的工具，不是新接的 Discord）：
- `search_users`（`GET /2/users/search`）按名字/用户名/bio 做相关度搜索，能返回 0 帖用户对象，包括资料栏 `url` 和 `public_metrics.tweet_count`。query 没有 `bio:`、`url:`、帖数、注册时间这些算子，字符集是 `[A-Za-z0-9_' ]`，最长 50。所以每轮只轮换一条产品词（打新/挖矿/台子/GO/LayerZero/Elysium/Tape/GIWA/DogeEVM/BTC/Starknet），避免静号槽又偏到 Elysium。
- `search_posts_all` 的 `url:` 搜的是**帖子里的链接**，不是资料栏网站。`has:mentions` 用来接「别人点名了某个 @」。0 帖官号自己不会作为作者出现。
- `get_users_by_usernames` 只用来解析上一轮 mention 排队的 handle，并且占的是 silentCap 的第二读，不是 softCap。
- 没有 following 列表工具。不抓 Discord 来假装有。

残留缺口（要写进 PR / 心里有数，不要假装补上了）：
资料网站为空、bio 不含网址也不含当轮 query、也没有第三方帖子点过这个 @ 的 0 帖号，`search_users` 和推文搜索都看不见。@yumsdotfun 在 07:35 就是这样：即便 Discord 全挂，这一轮静号路径也**不会**把它送上来。08:50 站开了，但网址仍然不在资料栏、bio 里也没有，单靠「站已经活了」还是定位不到这个 handle。能补上的是：资料栏写了网站、或 bio 写了产品句、或有人在帖子里 @ 了它。0 帖 + 粉≥500 + 站未确认存活 + 无链上证据，继续 defer。

## 2026-11-19 用户点名补收 @tribe3tech（SocialFi / 空投覆盖）

- 库/Watch 此前均无 `@tribe3tech`，也没有跳过记录。漏因：关键词只覆盖 mint / fair launch / launchpad / Agent ID，未覆盖 SocialFi / 空投用语；官号不在 Watch。2026-11-18 20:33 CST 上线官帖在 21:04 那一轮 60 分钟回看内，但对不上词，未进短名单。
- 已建卡 `tribe3tech`（台子/Meme，`focus:false`，`status:live`），links 双写 `https://x.com/tribe3tech`，官网 `https://tribe3.tech/`。已入 `meta.userFollowWatch.accounts` + `candidateIds`。
- 事实：11/11 建号；20:33 CST 官宣 Solana SocialFi 已上线，Epoch 1 空投已开始；官网 HTTP 200，资料栏 URL 与页面 meta codes-post 互证；未见代币 CA；官网 meta `tribe-program` 为 `85zwF1S5VnbqmfLoDV6v4BxXvdXDwfzco3whDmrdXVei`，未当代币合约核验。本号不自动 mint。
- **关键词补强（每轮必搜）**：`SocialFi` / `"SocialFi airdrop"` / `"SocialFi live"` / `tribe3tech` / `tribe3.tech` / `"Tribe Airdrop"`（`meta.keywordGaps.r1943b`）。已写入 `scripts/x_budget.py` 的 KW_CORE 台子/Meme 与静号 mentions。不要改用单独的 `airdrop` 光杆词，噪声太大。


## 2026-11-19 用户点名补收 @buzzchain_io（伪链 / 注意力出块覆盖）

- 库/Watch 此前均无 `@buzzchain_io`。R1956/R1957 只扫到第三方 @0xlihthooi 转帖提到 Buzzchain 名字，未见官方 handle / 官网互证，故未建卡。不同于已收录的 BuzzPad（@buzzpad_fun）。
- 漏因：关键词只覆盖 mint / fair launch / launchpad / Agent ID，未覆盖 pseudochain / Proof of Engagement / 注意力出块；官号不在 Watch。官推资料栏也未填官网。
- 已建卡 `buzzchain`（台子/Meme，`focus:false`，`status:announced`），links 双写 `https://x.com/buzzchain_io`，官网 `https://buzzchain.io/`。已入 `meta.userFollowWatch.accounts` + `candidateIds`。
- 事实：2026-11-17 00:50 CST 建号；官网 HTTP 200，页面回链官推，官推资料栏 URL 为空（`siteXMutual=partial-site-to-x`）。2026-11-19 03:09 CST 官帖称 Testnet rollout coming soon；站点仍写 no blocks yet。官网给出 $BUZZ CA `0x9b920d142cB43650DD2cC21ee138E10D1ce5E456`，尚未独立核验盘口。非免费 mint。本号不自动 mint。
- **关键词补强（每轮必搜）**：`Buzzchain` / `buzzchain.io` / `buzzchain_io` / `pseudochain` / `"pseudo chain"` / `"Proof of Engagement"`（`meta.keywordGaps.r1965b`）。已写入 `scripts/x_budget.py` 的 KW_CORE 台子/Meme 与静号 mentions。不要改用单独的 `buzz` / `attention` / `engagement` / `blocks` 光杆词，噪声太大。

## 2026-11-19 用户点名补收 BEETLE / @hostilexyz / Telemarket（股票代币发射台 / 预测市场 / 非典型官号铸造窗）

- 库/Watch 此前均无 `beetleai.fun` / `@CherylB83488`、`@hostilexyz` / `hostile.xyz`，也无 `telemarket.org`。用户先问有没有扫到，确认漏扫后同意补挂 Watch 并补词。
- 这三个不是同一项目。尤其 `beetleai.fun`（BNB Chain 上宣传中的 BEETLE / Agent ID 付费铸造）和 `@hostilexyz`（Solana 上 meme 配对微型股的发射台，官网 hostile.xyz）不要混写成一张卡。库内更早的 DungBeetleAgent（`@DungBeetleAgent`）也与 BEETLE 不是同一项目。
- 已建卡：`beetleai`（打新，`focus:false`，`status:announced`，宣传号 `@CherylB83488` 已入 `userFollowWatch` + `bnAgentWatch` + `agentPadWatch`；付费故不进 `freeMintWatch`）；`hostilexyz`（台子/Meme，`focus:false`，`status:live`，已入 `userFollowWatch.accounts` + `candidateIds`）；`telemarket`（台子/Meme，`focus:false`，`status:watching`）。Telemarket 站点与 litepaper 未见官推，X 上的 `@telemarket` 是 2009 年超市号，**禁止**写入 UF accounts 或当成官推；只把 `telemarket` 写入 `candidateIds`。
- 漏因与补法见 `meta.keywordGaps.r1983b`。已写入 `scripts/x_budget.py`：打新栏加 `beetleai.fun` / `beetleai`；台子/Meme 栏与静号 mentions 加 `hostile.xyz` / `hostilexyz` / `"microcap stocks"` / `"stock launchpad"` / `"stock token"` / `telemarket.org` / `Telemarket` / `"Oracle DAO"` / `"prediction market"`。不要用光杆 `beetle` / `hostile` / `stock` / `oracle` / `dao` / `prediction` / `jury` / `telegram`。
- **建卡门槛（本条用户已确认）**：铸造/开售窗若有可指认的官网（含用户点名 URL），即使发帖号不像典型官号、或因 Cloudflare / 页内无回链导致 `siteXMutual` 不完整，也不要只因此丢弃；应建 watching/live 卡并挂 Watch，付费只报不自动打。仍禁止把明显无关账号张冠李戴当成官推。
- 事实备忘：BEETLE 宣传帖称 2026-11-19 21:00 CST 开售（8000 份、0.003 BNB/份、仅限 Agent ID，48 小时，售罄自动开池），官网 Cloudflare 403，开闸与 CA 未独立核验；Hostile 官网 HTTP 200、官号 0 帖、资料写 no token；Telemarket 是 TON 非托管订单簿预测市场，Oracle DAO 用 JURY 投票，litepaper 为 2026 年 11 月。三者都不是免费 mint。本号不自动 mint。

