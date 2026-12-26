# RESULT R3527

- 时间：2026-12-26 18:16 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 114（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 40）
- GetXAPI: balance_total 113.913 -> 113.91 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 2, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2846 -> 2896 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=15 nonNft=13 | keywordSentToDs=10 | nonKwSentToDs=10 (probed=28)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 | dsFallback=false
- docsSynced: true (candidates=418, bytes=2998591)

## 新收录 (3 张)

- decode-ink｜DECODE｜@Decode_ink｜打新｜focus:false｜links.x=https://x.com/Decode_ink｜Ink 链极早期 NFT 项目官号，官方明示 coming_soon 并以「回复答对即登记」开放参与，符合两条收录门槛。
- astracoredex｜AstraCore DEX｜@AstraCoreDEX｜台子/Meme｜focus:false｜links.x=https://x.com/AstraCoreDEX｜官号 12-07 宣布 DEX launching soon，并开放 Early Tester Program（前 2000 名额和 1 万 U 激励），属极早期且仍可参与。
- kaspadollar｜KaspaDollar｜@KaspaDollar｜打新｜focus:false｜links.x=https://x.com/KaspaDollar｜Kaspa 核心开发者发起的首个去中心化稳定币项目官号，2026-10 公布、社区众筹刚完成，尚未上线，属极早期。

## 观察 / 拒绝

- watch (1): @Deoksangi（自述 GIWA 链官方吉祥物、有独立官网且被 alpha-1 捕获，但目前无任何 mint 或可参与动作，暂列观察。）
- reject (16): @AdamKnees（Snowflake 数据基础设施员工的个人 AI 内容号，无任何加密项目或发行入口。）, @0xPerth_（个人交易者/KOL 号，仅零散为 @fomo 站台，无自有项目官号或参与入口。）, @didi_xbt（个人 KOL 号，主体是 AI 工具/漏洞赏金内容并挂交易所邀请码，非项目官方推特。）, @PlotsOnSolana（Solana 农场游戏开发中，官号明示 no mint、no token、无需连钱包，游戏类按规则不收。）, @Nusantaralpha（印尼宏观与二级市场投资评论个人号，无项目官方身份与早期发行线索。）, @uppermuun3（NFT 个人号几乎全为转推，仅圣诞应景贴，无项目官方身份或发行预告。）, @liquidity4yew（纯个人吐槽/生活闲聊号，虽被聪明钱追踪捕获，但无任何项目或发行线索。）, @safishamsii（graphify（AI 代码上下文 SaaS，20 万+ 用户、GitHub 热门仓库）创始人个人号，成熟 Web2 产品，非加密早期打新。）, @lakzonevn（第三方 mint 日历/信息聚合号，转发他人项目开盘表，并非单一项目官号。）, @sick_nerdballer（ConsenSys 审计安全从业者个人号，内容为安全、量子话题评论，无项目预告。）, @J72MeDia（足球集锦剪辑工作室账号，与加密打新无关。）, @3d_punk（NFT 艺术家个人号，2021 年起在 OpenSea 等平台卖画，非新项目官号。）, @93bitmap（TapeOut/Bitmap 生态科普与行情 KOL 个人号，非项目方官号。）, @RAILGUN_Project（RAILGUN 社区教育资讯号，$RAIL 已上线多链，属老项目非新收录。）, @EMPEROR158519（加密分析师个人号，TapeOut 社区活跃成员，无自营新项目预告。）, @xing8047（个人观点 KOL，谈 TapeOut 信仰和行情，非项目官号、无参与入口。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3528)：ufNext=2896, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['GO盘']
