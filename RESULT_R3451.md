# RESULT R3451

- 时间：2026-12-25 04:15 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 150（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 114.937 -> 114.93 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 2, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2163 -> 2213 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=34 nonNft=31 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=50)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=421, bytes=2983573)

## 新收录 (1 张)

- magiconink｜magic internet ink (mink)｜@magiconink｜台子/Meme｜focus:false｜links.x=https://x.com/magiconink｜2026-12-23 新建极早期官号（tw=39/fwing=6），Ink 上自建 meme 发射台，交 kBTC 即可铸 Rune，功能刚上线仍可参与

## 观察 / 拒绝

- watch (2): @RGBMap_（极早期 RGB 资产注册和可用性协议，官方账号活跃，但还没有代币发行或可参与入口，先列入观察。）, @ApexRisingio（$APEX 已多链上线、账号 2024 年建号属老项目，本轮仅新增 Cronos/Base 发射台产品，暂列观察）
- reject (31): @coopernicus01（个人KOL号，仅评论Ink生态，无项目官号或可参与打新动作）, @JohnDoyleCape（Cape为蜂窝隐私通信公司，非加密打新项目，且已成熟运营）, @PlayInkfront（Ink链上策略游戏，规则明确排除游戏类项目）, @inkfast_trade（$IFA已发币上线，属已上线老项目，非极早期打新）, @inkgentic（Ink链AI agent交易基础设施，属基础设施类，规则排除）, @deepenfi（$DEEPEN已发币并交易46小时，属已上线项目）, @glu_sol（个人LP交易日志号，非项目官号，无打新动作）, @Kurtaku21（艺术家个人号，NFT已mint且结构混乱，非极早期打新）, @Everything_Alt（YouTube内容创作者/KOL号，非项目官号）, @a_barman_（AI推理市场创始人个人号，非加密打新项目）, @MynerBtcMine（MBTC 已在 Solana/Raydium 上线交易，内容全是买入喊单，不属于极早期、仍可参与打新的项目。）, @EtchytheAlpaca（10 月已在 Ethereum 和 Solana 上线交易的模因币，官号持续喊单持有，不属于早期未开盘打新。）, @zodl_app（成熟 Zcash 移动钱包（v3.24 已上架），属于已运营产品更新，不是打新发行。）, @NexaMoney（2021 年即已主网上线的 PoW L1，连续推出多个稳定版本，不是早期可参与项目。）, @kaepora（密码学顾问兼审计师的个人账号，内容以私人评论和小游戏为主，不是项目官方打新号。）, @commonwarexyz（Rust 共识和密码学基础库团队，属于明确排除的基础设施，无代币发行与参与入口。）, @Dialectic_Group（加密投资机构官方号，发布基金被投项目与 AI 交易赛宣传，无任何代币发行。）, @hryhorii77（Base 生态开发者个人账号，主推自己的 afterbook 应用，不是官方打新发行。）, @PairSync（股票和永续合约配对交易数据 API 工具，属于行情数据类，不是打新或电路类项目。）, @kaleidoswap（2024 年成立的成熟 BTC/RGB 钱包与兑换应用，本轮仅开源扩展 1.0 并迭代产品，非极早期且无可参与打新）, @Rocket_Swap_（2023 年建号的 DEX 常规运营，推文均为区间限价、活动页、RWA 话题营销，无任何早期或仍可参与的发行）, @Etch（英国品牌软件设计公司，内容为 CSS 会议、无线充电器等；与 @EtchytheAlpaca 撞名，与加密无关）, @Cokobar（尼日利亚活动/演出票务主办方，推文为圣诞与音乐节内容，与加密无关）, @ai2humannetwork（A2H 代币自 2026-05 已在 Base 上线，属已发币项目且账号 10 月起停更，非极早期）, @RGB_Bitcoin（RGB 协议官方资讯枢纽（2.9 万粉），内容为版本测试与漏洞赏金，属基础设施/媒体，无打新机会）, @KavianCoin（$KAV 已于 2025-07 上线的 Solana 老 meme，账号为高频 AI 新闻内容农场，无早期参与机会）, @Avimanyutwt（个人号（自称 stealth 创始人），推文为日常玩笑与 Claude 截图，无项目官号与发行线索）, @HODLonAnubis（$HODL已在Anubis链上线流通并有oftfun安全评分与持有者，属已发币Meme，本期无新mint/预售可参与，不符合极早期收录。）, @EMPEROR158519（个人KOL/爱好者号（Crypto Analysts），内容为转推、TapeOut社区闲聊与AVE红包互动，非项目官方号。）, @wildalps（个人摄影师NFT账号，LIGHT WITHIN免费mint已进行至107 mints，属个人艺术家作品而非加密项目极早期发射。）, @sweep_haus（Sweep为2023年成立的多链NFT启动/市场平台，INK Points与BNB链市场活动已成熟运行，非极早期仍可参与的新发射。）
- 404/失效 (1): @twinlockfun
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3452)：ufNext=2213, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['台子/Meme']
