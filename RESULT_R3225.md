# RESULT R3225

- 时间：2026-12-20 07:58 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 43（SmartFollow 17、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 0、五核心栏 KW 0、Mentions 0 + 候选复核 20）
- GetXAPI: balance_total 126.807 -> 126.76 | spendUsdEst≈0.0410
- smartFollow: {"calls": 17, "newHits": 1, "errors": 1}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 214 -> 264 (kept=50)
- laneReads: {"LayerZero": false, "Tape/电路": false, "GIWA": false, "DogeEVM": false, "BTC": false, "Starknet": false, "kwCore_打新": false, "kwCore_挖矿": false, "kwCore_台子/Meme": false, "kwCore_CAS20": false, "kwCore_GO盘": false, "kwCore_Elysium": false}
- keywordPromoted=0 nonNft=0 | keywordSentToDs=0 | nonKwSentToDs=10 (probed=14)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 | dsFallback=false
- docsSynced: true (candidates=418, bytes=2949643)

## 新收录 (3 张)

- hackedpunks｜Hacked Punks｜@hackedpunks｜打新｜focus:false｜links.x=https://x.com/hackedpunks｜项目账号简介明确写着「free mint on @RobinhoodApp」，首条推文配动图预告「非典型 mint，越早参与越好」；建号仅 14 天、仅 1 条推文、粉丝关注比极低，符合官方账号的极早期免费 mint 预告收录门槛
- neon-cores｜NeonCores｜@neon_cores｜打新｜focus:false｜links.x=https://x.com/neon_cores｜NeonCores 官方账号，3,000 枚像素 AI agent NFT 正以逐小时倒计时唤醒的方式公开开卖，官网与 awakened.fun 集合页均可参与，极早期且仍可参与
- opencomputent｜OpenCompute｜@opencomputent｜打新｜focus:false｜links.x=https://x.com/opencomputent｜OpenCompute 官方账号，建于 12-05，仅 9 个互关，官网可以直接训练模型；它用 pump.fun 创作者奖励支撑按需 GPU，属于仍处极早期的官方代币或产品发布账号

## 观察 / 拒绝

- watch (1): @ar15ink（Ink 链开发者个人账号，只有「basically free」「big brainers」等零散短句，没有明确说明自己的项目和开盘预告）
- reject (6): @BigmanOGxt（这是个人身份的 mint 信息速报 KOL 账号，推文全在点评他人项目（Amadeus、Wolf Gang 等），不是项目官方账号）, @mecalor0x（这是土耳其语 NFT 打新或倒卖个人账号，内容均为点评他人项目（Ant Colony、ScrapCage、Inkcels），不是项目官方账号）, @Invent_A_Story（这是 NFT 收藏家或艺术家的个人账号（建于 2014，逾 7000 推），内容是对其他项目进行「盯盘式」点评，不是项目官方账号）, @bokaiixu（中文 memecoin 实盘主播的个人账号，内容为实盘挑战与群推广，不是项目官方账号）, @0x_socratic（这是 Noir 钱包团队成员的个人账号，内容为隐私钱包 SDK、Zcash 适配等基础设施，不是打新项目）, @csp88g（这是 Noir 钱包或 Rhea 的增长负责人个人账号，内容为 Zcash NU8 科普与产品宣传，不是打新项目）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3226)：ufNext=264, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['挖矿']
