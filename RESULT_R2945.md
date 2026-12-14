# RESULT R2945

- 时间：2026-12-14 11:01 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 138（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 56）
- GetXAPI: balance_total 30.459 -> 30.31 | spendUsdEst≈0.1360
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1799 -> 1849 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=25 nonNft=22 | keywordSentToDs=18 | nonKwSentToDs=10 (probed=48)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=8 | dsFallback=false
- docsSynced: true (candidates=390, bytes=2852375)

## 新收录 (2 张)

- theunknownbnb｜THE UNKNOWN｜@theunknownbnb｜打新｜focus:false｜links.x=https://x.com/theunknownbnb｜BNB Chain 官号明确预告即将上线并公开 BNB 地址，12-12 建号极早期仍可参与
- dugamulticurve｜Duga｜@DugaMulticurve｜台子/Meme｜focus:false｜links.x=https://x.com/DugaMulticurve｜官号今日新建即发布动态联合曲线发射台研究视频并放出合约地址与 dev 锁定，处极早期且发射台仍可参与。

## 观察 / 拒绝

- watch (1): @Elysticxyz（命中基础设施/Marketplace 规则兜底转 watch | DS原判: Elysium 自适应杠杆永续基建，官号极早期（tw=7/fwing=5）发布多条预览视频并已公布 $ELYSTIC 合约地址）
- reject (25): @SparklingAI（自托管交易App已上线运营（Telegram/Web），推特271条，非极早期打新）, @UpscaleTrade（Web3 自营交易平台成熟运营（8659条推文、1.27万粉），无新发行）, @Sikes_（Public COO 个人号，仅发市场评论，非项目官号且无发行线索）, @0xend（gondixyz 联创个人号，历史号仅发表观点，无发行预告）, @MYTO_fantasy（Base 上梦幻足球游戏已上线免费开赛，属游戏且无代币发行）, @qryptbtc（抗量子金库产品，代币已在 Solana 上线（已给出 pump 合约地址），已过打新窗口）, @perpchute（Solana 黑客松基础设施工具，shadow 模式未上主网、无代币发行）, @RyleyOh（Art Blocks 工程师个人号，ChatEVM 免费 mint 已售罄，非项目官号且窗口已过）, @perptools（DEXTools 官方永续 DEX，产品早已上线并带推荐返佣，属成熟基础设施而非极早期打新。）, @OrdiLinkTrade（$ORDILINK 已在 Solana 主网上线并持续回购销毁、收手续费，属已发币项目；后续只是价格预言机功能更新。）, @crypto_ninjas（加密新闻媒体号，只做 CAS20、量子安全等资讯解读，无自身项目与打新入口。）, @newonpolsia（AI 建站平台的新用户应用播报号，所谓 coming soon 指纺织/电商工具上线，与代币打新无关。）, @Himpool_（已运营的匿名矿池，长期输出 Quantus、NEB 等挖矿教程，属成熟基础设施。）, @signyxtech（新币信号与策略回测工具号，只发文章链接，无自有代币发行或可参与额度。）, @NoosProtocol（NOOS 代币已上线并调整排放、持续销毁，首批服务商名额已满，处于中后期运营阶段。）, @EkuboProtocol（Starknet 上已成熟运行的 DEX，隐私兑换与 Shadow Accounts 数月前即上线，无新发行事件。）, @jaimalik（个人账号，Amca 创始人谈国防科技融资，与加密打新无关。）, @RuneXmoney（发射台代币$RUNEX已上线并持续回购燃烧，属已发币上线项目，非极早期新打新。）, @Zun2025（个人DeFi研究员/安全分析师号，输出观点与研报，非项目官方账号。）, @xing8047（个人社区KOL号，集中推广TapeOut/$BEM与游戏，非项目官方账号。）, @DX_VAI_（Web3内容创作者/KOL号，推广TapeOut $BEM系列，非项目官方账号。）, @FantasyWhales（自称机器人，发布“为何$X暴涨”类行情解读，非项目官方账号。）, @EMPEROR158519（个人KOL号，集中推广TapeOut/TapeFly/Tape Stream，非项目官方账号。）, @zh（个人软件工程师技术号，分享CLI钱包与AI工具，非项目官方账号。）, @xlayer（零推文、无简介的空号，无法判定为项目官号或极早期活动。）
- 404/失效 (1): @vi
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R2946)：ufNext=1849, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['挖矿']
