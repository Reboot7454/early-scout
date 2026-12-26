# RESULT R3525

- 时间：2026-12-26 17:16 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 124（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 48）
- GetXAPI: balance_total 113.977 -> 113.976 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 3, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": ["CALL DOG (@Call_Dog_) · 18:00 CST"]}
- ufCursor: 2746 -> 2796 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=19 nonNft=17 | keywordSentToDs=14 | nonKwSentToDs=10 (probed=34)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=418, bytes=2998662)

## 新收录 (2 张)

- aats-life｜AATS｜@AATS_life｜打新｜focus:false｜links.x=https://x.com/AATS_life｜项目官号 12-26 新建、仅 12 条推文，宣布 AATS（人工生命代币标准）刚在 pump.fun 上线，属极早期且仍可参与。
- call-dog｜CALL DOG｜@Call_Dog_｜打新｜focus:false｜links.x=https://x.com/Call_Dog_｜项目官号明确公布 $CA 在 Anubis Chain 首发与 600 名额白名单，官号确认 18:00 SGT 关闭，仍在窗口内可参与。

## 观察 / 拒绝

- watch (2): @arbarbhype（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 该账号自称基于 @Enter_Elysium 的套利基础设施，12-26 发布「soon」预热帖；账号创建仅 2 天、tw=8、fwing=9，属极早期、仍可参与的项目。）, @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 这是 DogeOS 生态的模块化发射台账号；testnet 已在 Chikyū 全开放，可用 DOGE 创建和交易，账号仍处极早期（tw=80、fol=60），因此符合收录条件。）
- reject (20): @UnderDogXmm（这是中文叙事或 Meme 的 KOL 个人账号，不是项目自己的官方账号；没有 mint 或预售的参与入口，按个人账号规则排除。）, @ClashbyClash（这是代理客户端 Clash 的官方账号（提供翻墙工具和 TestFlight 更新），与加密打新毫无关系，因此排除。）, @karnsaroya（这是 Re（再保险协议）CEO 的个人账号，时间线全是宏观金融评论和转发，没有打新或参与入口的预告，因此排除。）, @didi_xbt（这是个人 KOL 或红队 AI 账号，发布免费工具和段子，并带有交易所邀请码，不是项目官方账号，排除。）, @Deoksangi（这是 GIWA 链的吉祥物品牌账号，推文只有 GM 和活动照片，没有 mint 或参与入口的预告，属于老生态品牌号而非极早期项目，因此排除。）, @PlotsOnSolana（这是 Solana 农场游戏账号，且官号明确说明「no mint, no token, nothing to buy」；游戏类不收，也没有参与入口。）, @Nusantaralpha（这是印尼宏观投资研究账号，仅发布行情和宏观分析报告，不是任何项目的官方账号，也没有打新或参与入口预告。）, @liquidity4yew（这是个人随笔账号，时间线全是生活杂谈，没有项目定位，也没有任何 mint 或参与预告，因此排除。）, @miningunivers3（这是推广手机挖矿项目的资讯类 KOL 账号，不是项目自己的官方推特，因此不建卡。）, @oftcat（$OFT 代币已上线并运行 buyback/burn 与交易活动，属已发币的成熟 meme 项目，并非极早期首发。）, @J72MeDia（这是足球集锦剪辑自媒体，与加密打新无关。）, @Avimanyutwt（这是个人账号，内容为随机话题与免费额度转发，未见官方项目的极早期首发。）, @doginaldogs（在 DOGE 上铸造的 2023 年老牌 NFT 项目，已成熟运营，并非极早期。）, @deanhollis99（这是粉丝 11 的极小个人账号，内容为悬赏平台与生态互动刷量，无项目官方首发信息。）, @JackieWupimc（这是个人内容号，只发节日祝福和感悟，无项目官方公告或可参与首发。）, @Jiajia_OKX（OKX 社区大使个人账号，内容为直播抽奖与科普，属品牌媒体号而非极早期项目官号。）, @RAILGUN_Project（已上线多年的隐私协议社区教育号（$RAIL 已流通），非极早期、官网自述 not devs，无任何新发行或可参与机会。）, @3d_punk（个人 NFT 艺术家账号，非项目官号，最近一次销售为 10 月旧帖，其余为生活/新闻类个人发言。）, @EMPEROR158519（加密分析师个人号，内容为 TapeOut 生态体验与社区感想，非发行方官号，无新项目或 mint 预告。）, @xing8047（个人 KOL 号，内容为对 TapeOut 布道与转推视频感想，无项目官方身份、无任何发行或参与入口。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3526)：ufNext=2796, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['挖矿']
