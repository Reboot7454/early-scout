# RESULT R3453

- 时间：2026-12-25 05:15 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 154（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 114.915 -> 114.915 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2263 -> 2313 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=45 nonNft=41 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=54)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=4 | dsFallback=false
- docsSynced: true (candidates=424, bytes=2989786)

## 新收录 (2 张)

- harmonichq｜Harmonic Agents｜@HarmonicHQ｜台子/Meme｜focus:false｜links.x=https://x.com/HarmonicHQ｜项目官方账号仅4个月，自建发射台（launchpad），硬币可回购分红；当前仍可参与，符合「新收录只要求两条」标准
- noshilabs｜noshilabs (BAWK)｜@noshilabs｜打新｜focus:false｜links.x=https://x.com/noshilabs｜12月新建官号，官方自宣BAWK 4B模型铭文于Litecoin开mint、1,000只3D鸡可铸造，极早期且仍可参与

## 观察 / 拒绝

- watch (2): @SUPERQURVE（2026-12-24 新建、0 推文 0 简介 0 官网，仅有 alpha-1 捕获记录，无任何预告或可参与信息，先观察不建卡。）, @mefta_（TapeMind 电路验证工具原型，属基础设施/工具，非打新发行，暂列观察。）
- reject (30): @deepenfi（Ink 链上 LP 协议，$DEEPEN 已发币上线并成交 100 万美元，属已上线 DeFi 基础设施，非可参与的极早期打新。）, @glu_sol（印尼语个人 LP 晒单/收益日记号，非任何项目官方推特，无预告与参与入口。）, @Kurtaku21（NFT 艺术家个人号（2017 老号），推文是旧 mint 结构混乱的事后复盘，无新项目/仍可参与入口。）, @Everything_Alt（YouTube 加密内容创作者/KOL 号，非项目官方，推文为叙事观点与代币喊单，不收。）, @a_barman_（AskSurplus 联合创始人个人号，做 AI 推理路由基础设施，与打新无关且非项目官号。）, @tomsheffie（Looply（AI 冷邮件 SaaS）CTO 个人号，纯 Web2 创业内容，非加密项目官号。）, @favejohn_（生活向个人账号，推文为日常随笔，与加密项目发行无关。）, @goldsmols（0 条原创推文、仅转发，简介仅一个词，无官网无公告，无法确认为项目官号。）, @FalcoDuDee（体育/冰球球迷个人号（2011 老号），仅 1 条原创且与加密发行无关。）, @EtchytheAlpaca（该账号是已上线 meme 币（10 月发行）的吉祥物喊单号，每条都挂 CA，并非发射台官方账号）, @zodl_app（已上线的成熟 Zcash 钱包，正在发布 3.24 版本更新，属于迭代产品，并非打新）, @kaepora（这是密码学家 Nadim Kobeissi 的个人账号，发布审计、博客和观点，不是项目官方账号）, @commonwarexyz（已获融资的成熟区块链基础设施团队，推文只有链接，属于基础设施类项目，按规则不收录）, @Dialectic_Group（这是老牌加密投资机构，账号内容在展示被投项目和 DeFi Bench，不是早期打新标的）, @hryhorii77（这是 Base 上 afterbook 创始人 Greg 的个人账号，按个人号排除规则不收录）, @PairSync（该账号是股票与加密永续数据的统计服务账号，内容为行情播报，不是打新项目）, @TahTen（该账号自我介绍是 fan account，内容为个人评论和 memecoin 互动，不是项目官方账号）, @Rocket_Swap_（这是 2023 年就已上线的 DEX，账号内容只是营销问答，无任何新发行动作）, @Etch（英国网页设计公司旧号，内容为网页开发/Conference，与加密打新无关，系同名误配）, @hibachi_xyz（已运营的稳定币原生FX交易所，产品与机构化路线图上线中，非极早期可参与打新）, @ferma（2009年俄语游戏资讯站旧号，仅17粉，与加密无关，系同名误配）, @vanishree_rao（创始人个人号，非项目官号；Fermah积分与Ultramint预告均非自身官号发起的可参与打新）, @CNSpaceflight（中国航天发射新闻聚合号，非加密项目，无不含任何打新/代币动向）, @BigSm41708（低粉NFT倒卖号反复刷pump.fun同质meme，非项目官号，无独立项目定位）, @Cokobar（尼日利亚线下活动售票公司，实体票务业务，与加密打新无关）, @ai2humannetwork（Base上代币已发行四个多月、最近更新停在10月，属已发币老项目且无新mint）, @KavianCoin（Solana上AI内容刷屏的已发币memecoin，非极早期打新）, @AstroForge（太空采矿公司官号，非加密打新项目，无代币或可参与发行。）, @Avimanyutwt（个人号，内容为日常与AI闲聊，无项目发行或可参与打新。）, @HODLonAnubis（Anubis 链上已上线 meme 币社区号，非极早期可参与发行。）
- 404/失效 (1): @twinlockfun
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3454)：ufNext=2313, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['Elysium']
