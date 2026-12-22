# RESULT R3326

- 时间：2026-12-22 10:31 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 46（SmartFollow 17、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 0、五核心栏 KW 0、Mentions 0 + 候选复核 22）
- GetXAPI: balance_total 119.479 -> 119.428 | spendUsdEst≈0.0440
- smartFollow: {"calls": 17, "newHits": 3, "errors": 1}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2147 -> 2197 (kept=50)
- laneReads: {"LayerZero": false, "Tape/电路": false, "GIWA": false, "DogeEVM": false, "BTC": false, "Starknet": false, "kwCore_打新": false, "kwCore_挖矿": false, "kwCore_台子/Meme": false, "kwCore_CAS20": false, "kwCore_GO盘": false, "kwCore_Elysium": false}
- keywordPromoted=0 nonNft=0 | keywordSentToDs=1 | nonKwSentToDs=10 (probed=12)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=11 | dsFallback=false
- docsSynced: true (candidates=356, bytes=2881535)

## 新收录 (2 张)

- robonlabs｜Robon｜@RobonLabs｜台子/Meme｜focus:false｜links.x=https://x.com/RobonLabs｜Solana 机器人硬件发行平台官方账号，成立仅数日、仅6条推文、含预告视频与部件目录，仍可参与
- wearegfn｜Good for nothing｜@WeAreGFN｜台子/Meme｜focus:false｜links.x=https://x.com/WeAreGFN｜极早期 1/1 NFT 项目官方账号（仅7条推文、363粉），12-22 发 Drop 视频并称评论即加白，仍可参与

## 观察 / 拒绝

- watch (1): @xlayer（0 推文、空简介、无官网，仅被 @alephtape 提及，无法确认项目与参与方式，列观察不建卡。）
- reject (16): @yanyanista（Base 团队成员个人账号，发布活动与感悟，非项目官方账号且无打新预告）, @jeffcafe_（个人账号，内容均是 AI 与社会话题评论，与加密打新无关）, @CaptainChiotte（官方账号本身无原创推文，内容均为转推，属于个人 degen 账号而非项目官方账号）, @r_a_b_z（艺术创作者个人账号，作品已发售且账号历史久，非极早期发行）, @appllamaio（AI 应用产品（MCP/Skill）官方账号，产品已上线，未发现代币或打新预告）, @orbie_robot（开源家用机器人硬件项目，未发现代币、mint 或发行预告，仅提及 peaq 数据网络）, @poweruserlg（个人账号，内容均为 AI 安全与模型评论，无项目发行信息）, @hyperagentapp（AI 员工 SaaS 官方账号，产品已商业化，内容全为客户案例，无代币或打新预告）, @yanyanista（Base 团队成员个人号，内容为活动与生态宣传，非极早期可参与打新项目。）, @jeffcafe_（个人号，内容为 AI 与政策评论，无项目、无 mint 或参与入口。）, @CaptainChiotte（0 条官号原创、全为转推，且为个人 degen 号，无项目或参与入口。）, @r_a_b_z（个人生成艺术号，42 个 1/1 已在二级流通，属已发售老项目且为个人号。）, @appllamaio（AI 应用构建平台产品号，无打新/mint 或可参与发射动作，属应用层产品。）, @orbie_robot（开源家用机器人硬件项目，仅有研发与 peaq DePIN 构想，无代币发行或 mint 动作。）, @poweruserlg（个人号，内容为 AI 安全与模型评论，无项目、无参与入口。）, @hyperagentapp（AI 员工 SaaS 产品号，粉丝已万级并以案例营销为主，无代币或 mint 参与动作。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3327)：ufNext=2197, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['台子/Meme']
