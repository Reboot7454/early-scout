# RESULT R3785

- 时间：2027-01-01 05:01 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 147（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 108.095 -> 108.09 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 161 -> 211 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=38 nonNft=31 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=47)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=396, bytes=3004001)

## 新收录 (0 张)

- 无新增收录

## 观察 / 拒绝

- watch (3): @luciaprotocol（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 项目推特已公开 PRE-TGE 空投 Season 1，并开放 closed beta 申请；官号明确 TGE 在 2027 Q1，仍可参与。）, @caissonone（命中基础设施/Marketplace 规则兜底转 watch | DS原判: X Layer 上极早期的发币与发射台基础设施（tw 仅 31、创建于 2026-11-30），官号宣布 meme 交易对上线并持续扩展，仍可参与。）, @thequancat（X Layer 上量子猫 meme 已上线交易并接入 CAISSON 做配对资产，官号预告「新篇章」但无铸造/预售窗口，先列观察。）
- reject (31): @yalamega（NFT 社区 CM/合作中介的个人号（Founder @capitalalphaa），推文均为替 @g00z_NFT、@AlienatedRH 等第三方抽 GTD/FCFS 白名单，不是项目自己的官方推特。）, @xiaosu998（个人一级/信息流 KOL 号，推文是转贴别人的免费 X Layer 量子 NFT 铸造链接并做点评，不是项目自己的官方推特。）, @0xMiuChu（官号确实极早期（tw=9、fwing=7、有官网），但 $MICU 已于 12-31 发币上线并公布 CA、dev 钱包已烧币，属于「已发币上线」，不是开盘前预热。）, @chaddu（奥斯汀 Moontower Golf Club 创始人个人号，是夜光高尔夫球场的实体生意（waitlist 仅线下球场），非加密项目也无代币。）, @L0STE_（个人开发者账号（@superteamITA / @blueshift 成员），内容为 Solana 后量子签名路线图讨论，非项目官方推特且无自有打新标的。）, @VivekOnChain（AVAX 研究与内容型 KOL 个人号，推文为行情观点与长文研报，并非项目自己的官方推特。）, @Leanboysol（官号自述为 Solana 后量子签名硬件+解析器（基础设施），且 $LEANBOY 已在 pump.fun 上线、公布 CA 并已锁仓、DEX 可交易，属于「已发币上线+基础设施」。）, @getmoonstone（Pokémon 卡牌扫描 App（端侧视觉模型）处于 open beta，官号与官网均无加密代币、mint 或空投信息，非链上打新项目。）, @ashleywolf（开源社区维护者个人号（GitHub / 前 Yahoo），推文为公共领域日、FOSDEM 日程等，与加密打新完全无关。）, @collectible（天使投资人/交易员个人号（「It's Tony Time」），推文均为 pump.fun 喊单与跟单返佣战绩，并非项目自己的官方推特。）, @cuboplus（萨尔瓦多比特币教育项目官号，无代币发行或打新参与入口，也非极早期项目。）, @Quotrons404（ERC-404 系列已在 Ink 上铸造，并在 OpenSea 二级市场以 2 WETH 成交，非极早期且不可早期参与。）, @Treggs6（Seedplex 团队成员的推特个人账号，并非项目官号，且内容为观点评论，无打新入口。）, @StarknetBro（自动化发布的图片帖和 Telegram 引流，属于无名气 meme 社区号，没有项目官号或参与入口。）, @cubo_ai（萨尔瓦多 CUBO_ai 是全国 AI 教育项目官号，无代币发行或打新参与入口。）, @bestinslotxyz（BRC20 主要维护方与 BISDEX 基础设施团队，是成熟老项目，非极早期打新。）, @StarkMoustache（$STACHE 已经发币上线，并在 Pumpfun 上交易 82 天，属于已发行代币的 meme 号，并非极早期可参与新发行。）, @Ducatstable（Ducat 主网已于 12 月中上线，BTC 金库和奖励计划都在运行，属于已发币上线的 DeFi 协议。）, @moonmininghe3（2021 年已在 WAX 上线的 NFT 挖矿游戏，Phase 3 属游戏版本更新，非早期可参与打新项目，游戏不收。）, @sonsofsatoshi0（2024 年 Ordinals 项目已铸造发行，官号自 6 月起停更，无任何新铸造或预告。）, @MynerBtcMine（MBTC 已在 Solana/Raydium 上线流通并靠拉人推广，属已发币项目，非极早期打新。）, @EudemoniaCC（OKX 增长负责人的个人 KOL 号，发布生态活动与交易赛宣传，非项目官号、无可参与打新。）, @Astraluna66（占卜/内容类个人 KOL 号，发投资感悟与欧易推广，非项目官号、无打新标的。）, @liuxiaolin（仅 2 关注、1 条 0 互动推文的空壳个人号，无任何项目信息。）, @theaiagencysv（萨尔瓦多国家人工智能机构（ANIA）政府官号，属政府/基础设施，非加密打新项目。）, @StarknetDegenz（Starknet 社区 meme 币 $DEGENZ 已流通多年，属已发币社区盘，非早期打新。）, @bitcoinofficesv（萨尔瓦多国家比特币办公室（ONBTC）政府官号，发布国库与活动信息，非打新项目。）, @WAX_Tommy_io（WAX 大使/个人运营号，近 20 条全部为转推、无任何自营项目或首发动作，属成熟 WAX 生态成员，非极早期可参与打新。）, @AtomicHub（2020 年上线的成熟 NFT 交易市场（AtomicAssets），本轮仅发布 Pantheon/Advent Calendar 等既有商品推广，无新发行、无 mint 预告，属老平台/基础设施。）, @RGBAssociation（RGB 协议协会官方机构号，内容为漏洞赏金、峰会圆桌与生态支持声明，属于比特币 L1 协议标准与基础设施机构，既非新发射台也无 mint/预售，不收。）, @web3lgx（个人 KOL/内容号（Tape 社区专栏与日报作者），以采访、日报、抽奖内容为主，不是项目官方账号，也不存在可参与的 mint 或预售。）
- 404/失效 (1): @Santa999
- 软债探测：{"canton": 200, "glaze": "err", "tokenworks": 200}
- 下一轮轮换 (R3786)：ufNext=211, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['挖矿']
