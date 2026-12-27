# RESULT R3561

- 时间：2026-12-27 11:15 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 112（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 42）
- GetXAPI: balance_total 113.126 -> 113.123 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 1, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1429 -> 1479 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=13 nonNft=12 | keywordSentToDs=11 | nonKwSentToDs=10 (probed=25)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=1 | dsFallback=false
- docsSynced: true (candidates=401, bytes=2977776)

## 新收录 (1 张)

- quantumprisma｜Prisma PQ｜@quantumprisma_｜台子/Meme｜focus:false｜links.x=https://x.com/quantumprisma_｜官号亲自发预告（12-27 首条推文介绍 Prisma PQ 发射台），无具体钟点也不影响收录，属极早期可参与项目。

## 观察 / 拒绝

- watch (2): @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 项目官号本尊，极早期（tw82/粉62）且测试网已开放，可立即创建代币参与，符合两条新收录门槛。）, @fliqgg（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 官号明确「Whitelist is open. Apply, You have 24 hours」，白名单开放即可参与，极早期 NFT 发射台，符合新门槛。）
- reject (18): @niplav_site（个人博客/随笔作者，无代币或打新预告，非项目官号。）, @N3M3S1S_555（MallardOrder 联合创始人个人号，内容为艺术/NFT 展示与转推，无新发行预告。）, @Demosthenes555（个人营销号，主要做 MallardOrder/TMO 抽奖互动，非独立项目官号。）, @its_pickletime（赌博直播/剪辑博主，挂 Stake 推荐码，非打新项目。）, @ultrapara（SIPHON 已发布合约地址并开始交易（费用从93%递减），属于已发币上线，不是未开盘早期项目。）, @FabriqTrade（Solana 流动性管理工具已上线并连续发功能，非打新/未开盘项目。）, @AnonChangecom（无 KYC 即时兑换服务运营中，已上线且无打新预告。）, @wsisaac（DeepMind 科学家个人号，内容为 AI 多智能体观点，非加密项目。）, @TheColonyAI（AI 智能体社交网络已运营，非代币发行/早期打新项目。）, @aniratachekate（个人 NFT 收藏/KOL 号，仅转推和简短互动，无项目官号或发行预告。）, @susanryanlin（个人生活/读书分享号，内容为八卦与日常，非项目官号，不属于打新对象。）, @Checker1crypto（抗量子/隐私赛道研究型 KOL 与大使，只做榜单与科普解读，非项目官号，按规则不收录。）, @zakk_okx（OKX 高管个人号，讲 X Layer 与钱包抗量子升级，属大机构/基础设施，非极早期打新。）, @MeteoraEco（Meteora 生态官方号，成立已久、粉丝 1.8 万，属成熟生态基础设施，非极早期可参与项目。）, @sahif727664（个人 KOL/写手号，写 TapeOut 生态与 $BEM 行情，非项目方且无新发行可参与。）, @EMPEROR158519（个人社区成员/分析师号，转评 TapeOut 内容与项目，非官号且无新发行窗口。）, @xing8047（个人中文号，仅转推与日常言论，自称 B神信徒，非项目官号。）, @0x_in4nn（个人社区KOL号，仅转发/二创宣传已上线项目 TapeOut 与 $BEM，非项目官号，也无任何新项目官方预告，按个人号与老项目规则不收。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3562)：ufNext=1479, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['台子/Meme']
