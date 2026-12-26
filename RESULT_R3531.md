# RESULT R3531

- 时间：2026-12-26 20:16 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 124（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 50）
- GetXAPI: balance_total 113.825 -> 113.82 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 3, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 3046 -> 3096 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=18 nonNft=16 | keywordSentToDs=15 | nonKwSentToDs=10 (probed=33)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=5 | dsFallback=false
- docsSynced: true (candidates=417, bytes=2998933)

## 新收录 (2 张)

- icp-chinese｜TAPELIQUID｜@Icp_chinese｜Tape/电路｜focus:false｜links.x=https://x.com/Icp_chinese｜开发者自营官号主推TAPELIQUID（TapeOut×X Layer首个DEX，Accelerate二等奖），$TAPE 2100万硬顶无预挖，处极早期仍可参与，官号主动官宣并带官网/TG群）。
- techfun｜tech.fun ($TECH)｜@techfun｜台子/Meme｜focus:false｜links.x=https://x.com/techfun｜Solana发射台官方号，刚完成Meteora DBC迁移并官宣首期项目$INFR发射、持$TECH可分享每期新币2–3%供应，属发射台极早期仍可参与，入台子/Meme。

## 观察 / 拒绝

- watch (2): @x039panda（主要做 NFT GTD/FCFS 抽奖分发，非项目自己的官号；提及的免费 mint（如 BlockBondETH 1/1）属第三方，先列 observation。）, @lakzonevn（第三方每日Mint日历聚合号，汇总他人项目时间与价格，非项目自身官号预告，只列观察不建卡。）
- reject (21): @zhuifei008（个人交易 KOL 号，只有打狗频道与返佣邀请码，没有任何自营项目或可参与的新发行。）, @42space（42 已是成熟协议（YZi Labs/Dragonfly 等背书），产品与积分活动已上线，非极早期新发行。）, @uppermuun3（仅有 1 条 Gm 原创、其余全为转推，无项目定位、无官网、无任何 mint 或预售预告。）, @Sanity（Ian Clarke 的 Freenet 属互联网基础设施/捐赠型项目，明确非代币发行，按规则基础设施不收。）, @UnderDogXmm（个人中文叙事/热点搬运 KOL，只谈他人 meme 与新闻，无自营项目或发行预告。）, @0xPerth_（个人号，为已上线产品 fomo 做推广，非项目官号，也无新发行或开盘信息。）, @AdamKnees（AI 数据基础设施销售与播客号，与加密打新无关。）, @mynameisyahia（Context.dev 创始人个人号，且公开声明不做币，属传统 AI/爬虫工具。）, @wenhaocha1（普林斯顿 PhD 的 AI 研究/博客号，内容为模型 benchmark 与交易 bot 测试，非加密项目官号。）, @MynerBtcMine（自称比特币挖矿项目，但$MBTC已在Solana/Raydium上线交易并公开号召买入，属已发币上线项目，且无任何新发行可参与环节。）, @Stone141319（个人KOL内容号，写GenLayer/Elsa/TermiX等项目分析与自建DegenDNA小工具，非项目官方推特，不收。）, @nabimining（iOS已上线1.0.11的放置挖矿游戏，钱包连接仍在coming soon，属游戏类而非极早期打新发行。）, @Jackie1101081（个人KOL（游戏/AI行业评论），顺手用tapecode部署TapeToy小玩具，非项目官方推特。）, @J72MeDia（足球赛事/球员集锦剪辑媒体号，与加密打新无关，纯噪音。）, @web3lgx（个人KOL，发布TapeOut日报与TapeTalk访谈内容，非项目自身官号发行，不收。）, @3d_punk（NFT艺术家个人号，长期只转发，仅10月发过已过期的Phase2白名单表单，无进行中的早期项目发行。）, @iruletrenches（拥有 4.6 万粉丝的交易型 KOL 个人号，推文都是链战与 Solana/X Layer 行情观点，不是任何项目的官方账号。）, @oxrio_（自述为 AI 内容创作者，推文都是转述 TAPELIQUID、EmberWorldX 等项目，属于第三方 KOL/宣传号，不是官号。）, @lloyd_survives（个人加密探索者号，转发 TAPELIQUID、TapeGit 与 BlockBond 等他人项目，属于社区成员或 KOL，不是项目官方账号。）, @EMPEROR158519（自述为 Crypto Analysts，是个人分析或社区成员号，推文介绍 Chipet 等 TapeOut 项目，并非这些项目的官方账号。）, @xing8047（BEM/TapeOut 信仰者个人号，推文都是短链接与情绪表达，没有项目主体、官网或可参与的发行动作。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3532)：ufNext=3096, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['台子/Meme']
