# RESULT R3553

- 时间：2026-12-27 07:16 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 116（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 44）
- GetXAPI: balance_total 113.277 -> 113.276 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 3, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1029 -> 1079 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=15 nonNft=15 | keywordSentToDs=12 | nonKwSentToDs=10 (probed=28)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=2 | dsFallback=false
- docsSynced: true (candidates=407, bytes=2986030)

## 新收录 (2 张)

- backpackrm｜BACK/WBNB｜@BACKPACKRM｜打新｜focus:false｜links.x=https://x.com/BACKPACKRM｜官号明确公布 2027-01-05 18:00 UTC 在 PancakeSwap V2 公平启动，0 预售/0 团队额度，仍在极早期可参与。
- clinkfamily｜Clink｜@ClinkFamily｜台子/Meme｜focus:false｜links.x=https://x.com/ClinkFamily｜今日新建的以太坊发射台官号，已公布开放发币并支持自选配对/预售/锁仓功能，属极早期且可参与。

## 观察 / 拒绝

- watch (5): @TheColonyAI（AI agent 社交网络已上线运行、agent 注册活跃，但官号未发布任何代币/mint/白名单或空投预告，先列观察。）, @celar_cc（2026 年 10 月新建号、刚在 DAF 全球首次公开的合规机密计算项目，极早期但无代币/mint/白名单入口，列观察。）, @salekper（仅 178 粉、原文原创 0 条、6 条推文，仅可由官网 sterlinglabs.co 推断是新项目方，缺任何可核验预告，列观察。）, @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: DogeOS 生态模块化代币发射台官号，测试网已全面开放可创建并交易代币，极早期且仍可参与。）, @0xOmnia（Kinetiq/Markets 关联个人号，持续转述 Elysium 测试网 precompile 进展，但非项目官号、无 mint 或参与入口，先列观察）
- reject (15): @DCBK2LA（个人 KOL 兼咨询创始人账号，推文以体育闲聊和 @ATC_Markets、@Outcomexyz 推广为主，非项目官方发射号。）, @wsisaac（DeepMind 首席科学家的个人学术账号，讨论 agentic society 与治理，与打新无关。）, @DipaWeb3（社区经理/空投博主人号，靠转推抽奖与代发 NFT 赠送活动，不是项目官号。）, @SkeleBuddies（2023 年 1 月已上线的 4,444 个骷髅 NFT 项目，近一年仅 1 条原创防骗公告，属老项目。）, @FrizCollects（SkeleBuddies 创始人个人号，内容为为他人项目（RX Punks）发 GTD 抽奖，非项目官号。）, @Hey_Nahid_（以短视频、段子与接单软文为主的内容创作者账号，无自有项目或发射预告。）, @mas_0xx（个人 memecoin 交易员号，推文为 pump 链接与圣经段子，非项目官方号。）, @2013（空 bio、0 条推文的陈旧账号，无项目定位与任何官方预告，不是项目官号。）, @CrawlScan_（代币扫描工具已上线运营数月、持币分级代币已流通，属基础设施且非极早期打新项目。）, @Avimanyutwt（个人号/增长从业者，推文为日常吐槽与 Devin 推广，无项目官方预告。）, @EMPEROR158519（个人社区成员号，内容为 TapeOut 生态感想与互动贴，非项目官号。）, @MeteoraEco（Meteora 生态成熟官方号(2024 年起、近 3 万推)，内容为 shipmas 活动运营，非极早期新打新。）, @spockwoz（创始人个人号(项目另有 @corpus_protocol 官号)，$CORPUS 已存在且智能体已运行多日，非极早期新打新。）, @xing8047（个人号(1 条原创+19 转推)仅转发 TapeOut 相关内容，非项目官号。）, @UltraHardMoney（比特币与货币理论科普内容号，无自有项目、无 mint 或预售入口，非极早期打新标的）
- 404/失效 (1): @https
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3554)：ufNext=1079, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['Elysium']
