# RESULT R3407

- 时间：2026-12-24 03:27 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 153（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 58）
- GetXAPI: balance_total 115.68 -> 115.677 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 3080 -> 13 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=67 nonNft=65 | keywordSentToDs=19 | nonKwSentToDs=10 (probed=58)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=9 | dsFallback=false
- docsSynced: true (candidates=392, bytes=2933656)

## 新收录 (3 张)

- inkgoons｜InkGoons｜@inkgoons｜打新｜focus:false｜links.x=https://x.com/inkgoons｜官方账号明确面向免费 mint 收藏者，账号极早期（12-20 创建），@Ox_pms 正为其发放 GTD 白名单，仍可参与
- inkcelsunited｜Inkcels｜@InkcelsUnited｜台子/Meme｜focus:false｜links.x=https://x.com/InkcelsUnited｜Ink 链官方社区/Meme 账号，12-20 刚建号，正在招募组队并发布视频预热，仍可参与
- ocxtrade｜OCX｜@ocxtrade｜打新｜focus:false｜links.x=https://x.com/ocxtrade｜官方账号极早期（关注 10），链上衍生品协议测试网已上线，仍可参与

## 观察 / 拒绝

- watch (1): @starkfiapp（Starknet 开源 DeFi 终端/AI agent 工具，官号极早期但无代币或铸造预告，暂列观察。）
- reject (25): @Ox_pms（NFT 抽奖/GA 个人 KOL 号，转推为主，并非项目官方账号）, @Zexo_hype（个人 KOL/撸毛账号，内容为活动打卡与社区聚会，并非官方项目账号）, @ValloAmerica（个人创作者账号，仅预告自建 NFT Market 应用，并非代币或 NFT 打新发行）, @snappai_（AI 体育数据分析产品（a16z SR006），推广返佣码，并非加密打新项目）, @uncensoredlab（AI 研究工具已上线 20 项功能，属于 AI 产品并非加密打新或发行项目）, @autobrik（个人研究者账号（Mu Robotics），机器人数据基准项目并非加密打新）, @nuvel_sh（简介为空且 0 推文，2022 年老账号，无法确认为极早期可参与的官方项目）, @DAMM_Capital（量化DeFi资管机构，已上线Morpho/Arbitrum产品，非极早期打新项目。）, @Auto_Router（AI模型路由工具，已商用并招募试点，非加密打新项目。）, @Testnetly（测试网聚合导航媒体号，非项目方官号，不收。）, @ZKGraph（已发币上线Solana/Starknet，属老项目，不收。）, @dailydotxyz（成熟艺术平台，已长期运营并多次mint，非极早期。）, @nadoHQ（已上线交易所，Kraken团队背景，非极早期。）, @NeoVikingsCloud（云挖矿平台，已运营多年，属挖矿老项目，不收。）, @xbyt_org（已发币上线多链，属老项目，不收。）, @tydroHQ（已上线借贷市场，TVL超10亿，非极早期。）, @DenariaFinance（已上线永续交易平台，运营中，非极早期。）, @heypcbai（AI 硬件/PCB 设计工具平台，属基础设施类，非加密打新或发射项目。）, @OndoPerps（Ondo 旗下股票/商品永续平台已正式上线运营，非极早期可参与打新。）, @InkNameService（Ink 链 .ink 域名服务已上线一周并有子域生态，非极早期打新标的。）, @ProprXYZ（Hyperliquid/Polymarket 自营交易平台已运营并开放 waitlist，非极早期新打新。）, @SOCKETProtocol（2021 年起的老牌跨链路由基础设施，已发币且成熟运营，不在新收录范围。）, @mayan（成熟跨链兑换协议，运营多年且已有代币，非极早期可参与打新。）, @TacBuild（TAC 主网与 $TAC 代币均已上线，近期跨链桥安全事件，非极早期打新。）, @MaHaDi71Dm（个人 KOL 号，转发第三方免费 mint 与任务信息，非项目官方号，不收。）
- 404/失效 (1): @particxle
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3408)：ufNext=13, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['GO盘']
