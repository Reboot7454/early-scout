# RESULT R3419

- 时间：2026-12-24 09:28 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 158（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 115.533 -> 115.529 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 563 -> 613 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=77 nonNft=76 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=58)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=388, bytes=2933116)

## 新收录 (5 张)

- spacejellycoin｜Space Jellyfish ($JELLY)｜@spacejellycoin｜台子/Meme｜focus:false｜links.x=https://x.com/spacejellycoin｜该账号建号仅3天、只发了13条推文，官方推特明确发布 $JELLY 官号上线消息；这枚代币刚在 Robinhood Chain 的 DEX 上线数小时，且今晚有 Telegram VC，仍可参与且处于极早期。
- plumpshq｜Plumps｜@plumpshq｜打新｜focus:false｜links.x=https://x.com/plumpshq｜官号于12-15 新建，只发了2条推文，但互动量极高（1.8万浏览、1050 赞）；12-23 开放白名单申请，12-24 宣布选定社区开始 claim。这属于极早期、官方推特自己发布预告，且仍可参与。
- jailcatonbase｜Jailcat｜@JailCatOnBase｜打新｜focus:false｜links.x=https://x.com/JailCatOnBase｜该账号于12-23 新建，粉丝27人、还没有发推；官方简介写明「Launching on @crimepadwtf」，这是官号自己发布的极早期上线预告，目前仍可提前参与。
- vperp-io｜VPERP｜@vperp_io｜打新｜focus:false｜links.x=https://x.com/vperp_io｜官号自宣测试网已上线、主网等候名单开放，未发币且仍可参与，符合新收录两条门槛。
- manyfest｜Manyfest｜@manyfest_｜挖矿｜focus:false｜links.x=https://x.com/manyfest_｜Kaspa 生态极早期预测/保险市场项目，官号亲自发演示预告且互动高，仍可参与，无钟点不影响收录。

## 观察 / 拒绝

- watch (0): 无
- reject (29): @BertOnInk（该项目于2025年8月就已存在，有522条推文，$BERT 与 Inkscriptions 都已运行；目前主要发布纯 meme 图与 NFT 拍卖梗，不属于极早期打新，也不是仍可参与的铸造阶段。）, @FuzzyBull（这是 2021 年就存在的个人/KOL 账号，累计发推 6770 条；目前正在问粉丝要选哪个发射台（sentrylauncher/hookitfun），没有官方项目或官号预告。）, @vitorialima_42（这是 Notion 员工的个人账号，内容涉及写作、冲浪、科技观察和 Notion 内部分享，与加密打新完全无关。）, @galdayan1895（这是 Dial 创始人/CEO 的个人账号，主要讨论 AI agent 打电话，以及给 AI 配电话号码等 SaaS 话题，并不是加密打新官号。）, @lodhb（这是 TX Ventures 的投资人个人账号，内容涉及支付、金融科技和播客，没有项目官号或打新预告。）, @alysonisaacs（这是 Offseason 创始人/前 Meta 产品经理的个人账号，内容涉及健康与 AI 创业随笔，不属于加密打新。）, @thenetwork_com（这是 2021 年上线的“people search engine”老项目，官方账号零原创推文，只有 2 条转推，与加密打新无关。）, @maestrobots（2021 年即运营的老牌交易机器人，Maestro One 已多链上线，属成熟产品非极早期打新。）, @Testnetly（测试网导航/资讯聚合平台，内容为每日转述他人测试网指南，非项目方自身打新机会。）, @nadoHQ（Kraken 团队的 Ink 上永续/现货交易所已正式上线并办真实入金交易赛，非极早期可参与打新。）, @unseendotmoney（$UNSEEN 已发币交易并持续回购销毁，产品已上线运行，属已上线老阶段项目。）, @tydroHQ（Aave 赋能的 Ink 上借贷市场 TVL 已达 10 亿美元并接入 Kraken Pro，属成熟 DeFi 平台。）, @rivool_finance（面向财务顾问的 B2B 新银行金融科技项目，非加密打新/极早期代币机会，且官号几乎只转推。）, @pocketcoded（仅为 @pocketappx 的吉祥物小号，仅 1 条旧推文，非独立项目官号也无早期参与入口。）, @dobprotocol（RWA 代币化基础设施已分功能陆续上线，属基础设施类，非早期打新且无参与入口。）, @fixedratescan（固定利率借贷数据周报账号，非项目官号，无代币发行或参与入口）, @maxibitcat（个人 KOL 号发布 Kaspa/Bitcoin 评论，非项目官号，无打新动作）, @starkfiapp（已上线的 Starknet 开源 DeFi CLI 与 AI Agent 工具，无代币或预售，属基础设施）, @nexchain_ai（$NEX 已上线 Uniswap，预售结束并开放领取，已过打新阶段）, @zama_fhe（迁移留档号仅 1 条转推，无原创预告；Zama 为成熟 FHE 项目）, @ElanInsights（加密数据与解锁资讯账号，非发币项目，无参与或挖矿入口）, @KairosGems（晒单喊单 KOL 号，非项目方，无自有发行或参与入口）, @BullishCalls_（Meme 币喊单并向私人群引流的 KOL 号，非项目方）, @SOCKETProtocol（成熟跨链路由基础设施（2021 年起），无新发行或极早期参与机会）, @Immortal_ADP（空投资讯与推广活动频道，非项目官号，无自有权证发行）, @phantom_web3（个人 Web3 社区管理员/KOL 号，非项目官号，推文为泛泛观点与个人领 Pass，无打新标的。）, @MynerBtcMining（MBTC 已在 Solana/Raydium 上线交易，属已发币项目而非未开盘，宣传模板化且上线时间推至 2027Q4，风险高。）, @mayan（3.5 万关注的成熟跨链兑换协议，已大规模运营并与 Enso 等集成，非极早期、无发售窗口。）, @TacBuild（TAC 主网已上线且代币已迁移流通，属成熟项目，当前又处 TON<>TAC 桥被盗安全事件中，非极早期。）
- 404/失效 (2): @vy_network, @particxle
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3420)：ufNext=613, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['打新']
