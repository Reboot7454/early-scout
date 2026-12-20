# RESULT R3230

- 时间：2026-12-20 10:28 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 118（SmartFollow 17、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 5、五核心栏 KW 3、Mentions 2 + 候选复核 58）
- GetXAPI: balance_total 126.568 -> 126.441 | spendUsdEst≈0.1160
- smartFollow: {"calls": 17, "newHits": 0, "errors": 1}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 464 -> 514 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": false, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": false, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": false, "kwCore_Elysium": false}
- keywordPromoted=23 nonNft=18 | keywordSentToDs=19 | nonKwSentToDs=10 (probed=47)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=9 | dsFallback=false
- docsSynced: true (candidates=413, bytes=2943705)

## 新收录 (1 张)

- opalbitproject｜OpalBit (OPBT)｜@OpalbitProject｜挖矿｜focus:false｜links.x=https://x.com/OpalbitProject｜CPU 优先的 RandomX PoW 新币，无预挖，公开测试网 2027-01-10 开放，极早期且仍可参与，按挖矿收录

## 观察 / 拒绝

- watch (3): @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: DogeOS 上极早期发射台（粉丝52、推文53），官号持续发布开盘机制预告且仍可参与，予以收录）, @StarkQuanta（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 官号 2026-12-08 新建、仅 5 条推、有独立官网与开源 Cairo 合约，Starknet 无许可 NFT 发射台已主网运行、Genesis 付费 mint 仍可参与，属极早期且可行动。）, @yoi_doge（自称在 DogeOS 上建 DEX 聚合器 packswap_xyz，但现时全为 DogeOS 生态宣传、无 mint/预售或开盘预告，且以个人号发声无可核验项目官号。）
- reject (25): @mecalor0x（个人 NFT 撸毛/评论号，非项目官方推特，仅转述他人项目且无自有发行。）, @Invent_A_Story（个人艺术家/早期猎手号，仅转发他人 free mint 线索，非项目官号。）, @0x_socratic（noir_wallet 个人 builder 号，属已上线钱包基础设施，无 mint/打新入口。）, @csp88g（noir_wallet 增长负责人个人号，内容为增长与科普，非项目官号。）, @0xBANDAL（Monad/Backpack 生态 yapper 个人号，9 万推文刷屏，无项目与发行。）, @wormandwalnut（Midjourney 生成艺术个人号，无项目、无官网、无发行或参与入口。）, @VerticalxAI（AI 自主工程师公司招聘预热号，无代币、无 mint，属非加密基础设施类。）, @peterdolan（Vertical 创始人的个人号，仅融资与招聘宣传，个人号不收录。）, @authenticexit（uncensored.com 创始人个人号，内容零散，无打新项目或参与入口。）, @worglprotocol（官号极新但 WORGL 已在 Solana 上线可交易，属已发币非打新，且账号曾被封风险高。）, @perptools（DEXTools 官方永续合约 DEX，早已上线运营，属于成熟项目，不符合新收录条件）, @unlostmoney（BTC/KAS 密钥泄露资产救援与认领服务，已上线且没有发行或挖矿机会）, @flarememecoins（Flare 链上数据与资金流向播报号，属于资讯和数据媒体，无发行或可参与机会）, @daoviet1983（Pi-GCV 社区个人号，20 条全为转推，没有官号原创预告）, @Nguyet888888（Pi-GCV 社区个人号，仅 1 条原创社群感言，无任何打新预告）, @LinMinhPiG7s79（Pi-GCV 和平联盟社群号，内容为防诈骗公告，非项目官号）, @Phuocdientyphu（Pi-GCV 社区线下俱乐部个人号，内容为社群活动，与打新无关）, @PharaPrada72322（Pi Network 泰国社区个人号，3 条内容为社群线下活动，无项目预告）, @OrdDropz（老项目（2025 年建号、逾万条推），本轮仅 1 条原创且为转述 OrdinalsPoker 拍卖，无新发射/仍可参与动作。）, @Swedish_uranium（铀/金属矿业新闻资讯媒体号，非加密项目官号，无任何代币或打新动作。）, @queenalysoor（个人交易 KOL，内容为 memecoin 做多/做空观点与八卦，无项目官号身份与可参与发行。）, @Zefeng0618（个人喊单号，反复为已存在的 BEM/TapeOut 站台，无自有官网、合约或可参与发行。）, @Antseed（已有成熟产品与真实营收（日付 $20K）、fol 1.4 万且建号近一年，仅招募 Mac 算力 waitlist，非极早期打新。）, @csigmafinance（2023 年成立的 RWA 稳定币收益协议，本轮只有活动与产品宣传，无代币首发或可参与 mint，LayerZero 关联未核验。）, @zh（个人开发者/技术博主，写 CLI 钱包与 XMPP 插件等开源工具，无项目方官号身份与任何发行。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3231)：ufNext=514, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['挖矿']
