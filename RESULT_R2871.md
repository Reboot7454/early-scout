# RESULT R2871

- 时间：2026-12-12 22:01 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 151（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 50）
- GetXAPI: balance_total 42.789 -> 42.629 | spendUsdEst≈0.1490
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1216 -> 1266 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=66 nonNft=63 | keywordSentToDs=15 | nonKwSentToDs=10 (probed=64)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=stop) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=5 | dsFallback=false
- docsSynced: true (candidates=435, bytes=3008468)

## 新收录 (0 张)

- 无新增收录

## 观察 / 拒绝

- watch (1): @galenlowkey（个人号连发六贴阐述高杠杆链上永续交易所构想，定位极早期，但没有项目名称、官网，也没有官网自发布的发行预告。）
- reject (24): @morenatiyahh（拉各斯模特、创意总监个人生活号，只有自拍和随笔，既无项目官号，也无任何发行或参与入口。）, @yaowenjiaozi_（中文KOL兼社区CM个人号，内容为玩游戏、抢NFT的体验贴，不是项目官号，也没有自己发行。）, @distractedm1nd（Zcash Labs 技术成员个人号，讨论PoW与量子安全，无自身项目发行。）, @blakeminhokim（Myosin 联合创始人个人号，项目是企业AI GTM OS，属基础设施软件，无代币发行与打新参与。）, @Aryonchain（CMT Digital 研究员个人号，以行业评论与投研为主，非项目官方发行账号。）, @m_mark_0（Allium 产品人员个人号，原创只有1条，几乎全是转推，无项目预告与发行。）, @pooja_eth（Rain 产品负责人个人号，稳定币卡业务已上线成熟，无新发行，也无早期参与入口。）, @pat_mayr（Prelude 联合创始人个人号，内容为链上保险与AI安全的观点长文，无代币发行与参与入口。）, @xparadigms（Four Pillars 联合创始人的机构研究个人号，谈韩国监管和 LayerZero 验证者，不是新项目发行账号。）, @Icebergdotcash（已发币上线并有实际交易与回购数据，属成熟运营项目，非极早期打新。）, @TekiiiMP（个人KOL/撸毛号，非项目官号，且内容为测试网交互与抽奖。）, @BreathOfEstova（游戏项目且已Public Alpha上线，游戏类明确不收。）, @crypto_ninjas（新闻资讯媒体号，纯CAS20标准科普解读，明确不收。）, @lakzonevn（第三方mint日历聚合号，非项目官号，只转述他人mint信息。）, @playcambria（游戏项目且$RSGP已发币上线交易，游戏类不收。）, @Dogepay_DRC20（DRC-20代币已发行并运营市场，非极早期新项目。）, @DeVinci__Bot（机器人call信号服务号，非项目发行方，属工具类。）, @rwaperp（RWA永续交易平台已运营并进入reduce-only模式，非极早期打新。）, @Payward（Kraken母公司成熟金融集团，非极早期打新项目。）, @NoosProtocol（已发币并运行主网排放与 DEX 流动性池，属成熟生态而非极早期可参与打新。）, @flarememecoins（仅为 Flare meme 币查询/数据分析账号，非项目首发或可参与打新项目。）, @qivaliseu（受监管欧元稳定币（EURqi），已发 MiCA 白皮书，仅限合作方接入，公售要 2027，非极早期可参与打新。）, @Anchorage（2018 年老牌数字资产托管与基础设施平台，非极早期打新项目。）, @RWA_xyz（老牌 RWA 数据仪表盘/合规数据平台，非极早期可参与打新项目。）
- 404/失效 (1): @TheVIPER0224
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R2872)：ufNext=1266, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['台子/Meme']
