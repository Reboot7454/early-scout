# RESULT R3671

- 时间：2026-12-29 19:46 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 140（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 109.951 -> 109.945 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 695 -> 745 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=40 nonNft=38 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=40)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) err (HTTP Error 500: Internal Error) -> fallback json_object ; flash(json_object) err ('NoneType' object is not subscriptable) ; deepseek-chat failover ok n=4 | dsFallback=false
- docsSynced: true (candidates=449, bytes=3055930)

## 新收录 (6 张)

- okpadfamily｜OKPad｜@OKPadfamily｜台子/Meme｜focus:false｜links.x=https://x.com/OKPadfamily｜X Layer 上的极早期发射台，官号仅 1 条推、关注 35，官方自己发出预告称「最终测试中、开启通知」，仍可参与。
- outlay-xlayer｜Outlay｜@outlay_xlayer｜Tape/电路｜focus:false｜links.x=https://x.com/outlay_xlayer｜新官号仅 1 条推文，官号自己发「Soon on X Layer」预告，极早期且无钟点要求，按新门槛收录。
- meridianxlayer｜Meridian｜@MeridianXLayer｜Tape/电路｜focus:false｜links.x=https://x.com/MeridianXLayer｜新官号仅 1 条推文且自称 built on X Layer，官方自己预热 24/7 代币化股票指数，极早期符合收录。
- floatxlayer｜Float｜@floatxlayer｜Tape/电路｜focus:false｜links.x=https://x.com/floatxlayer｜新官号仅 1 条推文，明写 Powered by X Layer 并预热 AI Agent 信用贷，官方自宣即收录。
- xo-xlayer｜XO｜@xo_xlayer｜打新｜focus:false｜links.x=https://x.com/xo_xlayer｜官方号自己发推称 $XO 今日在 vectdotfun 上线、CA 将在官号首发，极早期且仍可参与，收录。
- atropyle｜Atropyle｜@atropyle｜Tape/电路｜focus:false｜links.x=https://x.com/atropyle｜X Layer 上 TapeOut 电路驱动的继承/钱包恢复极早期项目，官号已上线主网并有外部用户 vault，仍可免费参与。

## 观察 / 拒绝

- watch (3): @HumanBehindArt（艺术类新号有官网定位，但官号 0 推文，尚无 mint 或参与预告。）, @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: DogeOS 上极早期的可编程代币发射台，官号确认 testnet 已全面开放、仍可参与，符合极早期且能动手的门槛。）, @payoff_fi（X Layer 测试网结构化产品项目，官号仅 2 条旧推（10 月），近期无新动态，暂列观察。）
- reject (25): @wavespeed_ai（成熟 AI 媒体生成平台，已上线运营，非极早期打新项目。）, @SkrimpOnInk（Meme 币已公布 CA 并开放交易，属已发币上线。）, @muallimin_biri_（个人账号，仅寒暄推文，无项目或打新信息。）, @quantperp（已发行 $QUANT 并 DEX 上线，私募主网仅限 waitlist。）, @outliercapx（股票投资研究个人/媒体号，非加密打新项目。）, @baobab_ventures（VC 基金账号，无推文与可参与的打新入口。）, @planet_forgecom（Solana 链游，已发 pumpfun 代币并进入 Season 4，非打新。）, @Suirift（Sui 链 Idle RPG 游戏，已上 testnet 并开放 Arena，规则不收游戏。）, @PlayBroodxyz（AI 世界模拟游戏，已开服上线，规则明确不收游戏。）, @leftclickbuynft（建立于 2009 年的成熟 NFT 艺术家个人大号（1.6万关注），只是日常发帖，无打新或极早期发行。）, @HODLonAnubis（$HODL 已在 Anubis 链上线并自晒 2000 万美元市值，属于已上线老项目而非极早期打新。）, @RGB_Pioneers（这是集合 RGB 生态快讯的新闻聚合号，非项目方自身官号，也没有自己的发行或 mint。）, @MrKqyre（个人 KOL / 研究者号，自建 TapeOut 周边 Telegram bot 与 NEED2BUILD 工具，非项目官方发布主体。）, @OnChainGm（已成型且多链覆盖的每日打卡 / 水龙头聚合平台（2.8 万关注），不是极早期新项目。）, @AstraCoreGlobal（这是 Anubis 链上的钱包基础设施项目（2023 年成立），仅转发他人 $CALLDOG 白名单，不是早期打新主体。）, @Anubis_Labs（这是 Anubis Chain 的生态孵化与资本机构号（2022 年建、4800 关注），发的是品牌与打假声明，无早期可参与发行。）, @CryptoLoser9（这是中文 KOL 个人号（洪七公），内容为 TapeOut/TapeTape 观点与体验帖，非项目官方发布主体。）, @bittensor（Bittensor 已是成熟老项目并早已上线发币，非极早期可参与，官号几乎只转推。）, @Rocket_Swap_（RocketSwap 2023 年即已上线运行，是成熟 DEX 产品，非极早期可参与标的。）, @siroccofinance（Sirocco 已在 X Layer 主网上线运行并完成黑客松排名，属已上线 DeFi 产品，非极早期可参与。）, @usekrisis（Krisis 是已上线主网的链上风控/基础设施工具，非打新发行，且近推为抽奖互动，不符合收录门槛。）, @Khasiontape（Khasi 是已在 TapeOut/X Layer 上线的社交应用，属应用基础设施且非早期发行项目，排除。）, @BruceBlue（BruceBlue 为个人 KOL/基金会志愿者账号，长期高频写作，属个人号，按规则排除。）, @luyuban69（中文 KOL/Alpha 猎人个人号，内容为抽奖与项目点评，非项目官方号。）, @zakk_okx（OKX 高管个人号，发布钱包与 X Layer 抗量子进展，非独立打新项目官号。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": "err", "tokenworks": 200}
- 下一轮轮换 (R3672)：ufNext=745, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['台子/Meme']
