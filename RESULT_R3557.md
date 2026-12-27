# RESULT R3557

- 时间：2026-12-27 09:15 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 128（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 50）
- GetXAPI: balance_total 113.199 -> 113.19 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1229 -> 1279 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=23 nonNft=22 | keywordSentToDs=15 | nonKwSentToDs=10 (probed=39)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=5 | dsFallback=false
- docsSynced: true (candidates=408, bytes=2987869)

## 新收录 (2 张)

- rooted-pad｜ROOTED｜@rooted_pad｜台子/Meme｜focus:false｜links.x=https://x.com/rooted_pad｜官号首帖即发布 Solana 发射台项目定位（按创作者链上历史回馈持币者），粉丝 4、仅 1 条推文，属极早期可参与候选。
- cembnb｜Post-Quantum Agents (BEP-736)｜@CemBNB｜打新｜focus:false｜links.x=https://x.com/CemBNB｜BNB Chain 极早期后量子项目官号，已上 BSC Testnet 开放 60 秒测试并预告 Phase 2 后量子发射台，仍可参与。

## 观察 / 拒绝

- watch (2): @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: DogeOS 背书的极早期模块化发射台官号，testnet 已全开放，可即时创建并交易代币，属可参与状态。）, @Avimanyutwt（自称 stealth 创始人，但推文多为 Devin 等第三方内容搬运，无项目名与参与入口，先列观察。）
- reject (21): @SkeleBuddies（已上线NFT合集（4,444枚），非极早期可参与打新，仅发防骗公告）, @FrizCollects（个人创始人号，内容为NFT持有者抽奖与日常，非项目官号打新）, @N3M3S1S_555（个人艺术家号，内容为MallardOrder生态日常，无新项目预告）, @Demosthenes555（个人联合创始人号，内容为抽奖与观点，非项目官号打新）, @its_pickletime（个人主播/博彩剪辑号，内容为老虎机与直播片段，非项目官号）, @AnonChangecom（已运营的免KYC兑换服务，非极早期打新，属基础设施）, @wsisaac（DeepMind科学家个人号，讨论AI智能体术语，非加密项目）, @TheColonyAI（AI智能体社交网络，属AI基础设施/产品，非加密打新）, @aniratachekate（个人NFT收藏者/KOL号，内容为转推与短评，非项目官号）, @realworldjohn（个人号，内容为动漫与日常，无打新或mint预告）, @2013（空号：0 推文、无简介、无官网，不具任何项目或发行线索。）, @CrawlScan_（已上线运营的代币扫描工具（40 万+次扫描、持币分级付费），非极早期发行/打新标的。）, @Balder13946731（美股/AI/量化宏观解读 KOL，非项目官号，无任何早期发行或可参与动作。）, @cherryPayment（中文美股与 AI 产业分析 KOL（原名 mark），无项目发行或参与入口。）, @kimasendorf（个人数字艺术家账号（pixel sorting、monogrid 作品发布），非项目官方发行号。）, @henghaer123（中文美股/AI 与宏观观点 KOL，无项目方身份或早期发行信息。）, @EMPEROR158519（TapeOut 生态个人社区号/参与者，发帖为转述 Chipet 玩法与产品反馈，非项目官方号也无新开盘或可参与额度。）, @Checker1crypto（后量子/隐私 L1 研究型 KOL 与 @qlyphsxyz 大使，只做线程科普与数据统计，非任何项目官方号。）, @unbearableKnife（个人加密艺术家账号，fully onchain dying system 系列已持续发行并被收藏，非极早期新盘且无待参与额度。）, @boomer_btc（Barefoot Mining CEO 个人号，内容为比特币挖矿与区块大小政策讨论，无新项目发行或可参与额度。）, @xing8047（个人观点的 Tape/电路社区账号，bio 明确「仅个人观点」，无项目发行与参与入口。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3558)：ufNext=1279, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['GO盘']
