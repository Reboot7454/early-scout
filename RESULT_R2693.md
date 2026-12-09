# RESULT R2693

- 时间：2026-12-09 14:23 CST
- provider: shared-x（连接器逐条提示共享日额：首批读后最高 549/1000，开跑前约 550；末次读后 523/1000，ample；未切付费 GetXAPI）
- xBlocked: false
- xReads: 25（共享 X：searchPostsAll 24 = UF 4、必盯 4、六薄栏独立 KW 6、静号 BTC mentions 1、核心栏 5 含打新、薄栏 mentions Starknet/Tape/GIWA 3、其余 mentions GO盘 1；另 getPostsById 1 读 Polysium X 长文，只返回标题）
- remainingBefore: 约 550；remaining: 523/1000
- mode: ample；softCap 18 / minSpend 18；silentCap 2
- GetXAPI: 0 次；spendUsdEst $0（开跑 getxapi_client me 余额 balance_total 38.416，未动用）
- ufCursor: 1650 @burybud → 1700 @squeez7z（50 号，1650-1699，末号 @petaliaworld）。新收 @oncurbfun 追加到 UF 表尾（UF_LEN 3042）。
- laneReads: UF shared-x 4；必盯 shared-x 4；六薄栏独立 KW（LayerZero、Tape/电路、GIWA、DogeEVM、BTC、Starknet）全部 shared-x；核心栏 5（打新、挖矿、台子/Meme、GO盘、Elysium）shared-x；静号 BTC mentions shared-x；薄栏 mentions Starknet/Tape/GIWA shared-x；其余 mentions GO盘 shared-x
- mentions 轮换：本轮薄栏 mentions Starknet / Tape/电路 / GIWA，其余 mentions GO盘；下一轮 mentionsNext=["LayerZero", "DogeEVM", "BTC"]，mentionsNextRest=["Elysium"]
- 静号轮换：本轮 BTC；下一轮 silentNext=Starknet
- kwDeferred: ["silent user/search（共享 X 连接器无 user-search；本轮共享 ample，未用付费 GetXAPI）"]
- 备注：13:53–14:03 CST 有一次未提交的 R2693 尝试（/tmp/r2693，未改 data.json、未推送）；本轮 14:18 CST 重新全栏拉取 24 条查询。

## 新收录

- oncurb（On Curb，@oncurbfun）台子/Meme，Robinhood Chain。官号 2026-12-06 建号，28 粉 / 45 帖，bio “Memecoins that keep market hours. A launchpad on Robinhood Chain, built on a Uniswap v4 hook.”，资料栏网站 http://oncurb.fun。官号 2026-12-09 14:12 CST 回复：https://x.com/oncurbfun/status/2130545997608833486 “we go live on RH chain this week: one-click memes, fully custom utility coins, and templates...”。官网 https://oncurb.fun HTTP 200，标题 “On Curb”，页面回链 x.com/oncurbfun，双向互证；/api/live?net=mainnet 返回 n=1，testnet n=11。无具体上线钟点。focus=false。已追加到 userFollowWatch 表尾。
- DeepSeek：dscall.py 与 scripts/deepseek_chat.py 两次被本机 Auto-review 以 “error occured while classifying this action” 拦下，未发出请求。dsFallback=true：本地按同等规则判断，收录 On Curb。
- 观察未收：@0x_Polysium（Polysium，Elysium 预测市场 “coming soon”，2026-12-09 建号 9 粉，资料栏无网站，X 长文只返回标题 “What is Polysium?”；早前 @polysiumevm 亦因过瘦不收）；@TensorLabs_Ely（仍是 GM 叙事帖，无新证据）；@starkyonsol、@getstarklo（维持）；@Enter_Elysion（bio 自称 community-run Elysium parody）；@courdotfun、@VeilVault_PQ、@RGBVOX（静号送审 1，无新证据）、@WiwaToken 维持。

## ≤2h 窗口

- 无新的 ≤2h 开盘/开 mint 窗口（库内结构化日程 now-30min～now+2.5h 无开始时间；本轮帖子无新带钟点预告）。
- 已知较晚窗口：KitzyClubz GTD 12-09 22:00 CST / Glass $GLASS 12-10 01:00 CST，不在 ≤2h。

## silentAccounts

- ran: true（BTC 轮换：silent mentions shared-x；user/search 未跑）
- seen/sentToReview/admitted/skipped: 54/1/0/53（too_many_posts 49 + already_in_library 3 + not_new 1）

## 软债

- Canton 200；Glaze 403；TokenWorks playground 200 → lastChecked 2026-12-09 14:23 CST

## notify

true — 真新收录 oncurb（@oncurbfun）。

alert:
【早期打新雷达 R2693】
新收录 On Curb（@oncurbfun）：Robinhood Chain 上基于 Uniswap v4 hook 的分时段开盘 launchpad，官号 14:12 CST 称本周上线；官网 oncurb.fun 与官推双向互证，主网 live 接口已有 1 个池。
观察未收：Polysium（@0x_Polysium，Elysium 预测市场 coming soon，无官网）。
≤2h 无新窗口。本轮 DeepSeek 调用被拦，本地兜底筛选（dsFallback）。
面板 https://reboot7454.github.io/early-scout/

- docsSynced: true
- discordPeekDeferred: true（本轮无浏览器补 Peek）
- dsFallback: true
- pushSha: 9593cb8（origin/main，含 data.json + docs/data.json）
- pushFailed: false
