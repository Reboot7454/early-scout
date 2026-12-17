# RESULT R3125

- 时间：2026-12-18 05:59 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 128（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 50）
- GetXAPI: balance_total 136.628 -> 136.489 | spendUsdEst≈0.1260
- smartFollow: {"calls": 18, "newHits": 4, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1448 -> 1498 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=28 nonNft=27 | keywordSentToDs=15 | nonKwSentToDs=10 (probed=41)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=5 | dsFallback=false
- docsSynced: true (candidates=430, bytes=2924346)

## 新收录 (1 张)

- rapidchainio｜Rapid Chain｜@RapidChainIO｜打新｜focus:false｜links.x=https://x.com/RapidChainIO｜项目官方推特宣布 RAPID 私募轮（MEXC 上市轮）已正式开始且仍可参与（sale.rapidchain.io），官号自己发布了销售公告，属于可参与的打新。

## 观察 / 拒绝

- watch (5): @Hasdot313（第三方社区moderator号，代发@DustBunnies_RH未开盘mint白位，官号自身未见预告，故只列观察。）, @orisondev（极早期空壳官号：有独立官网orison.dev、关注3、推文0，尚无任何预告或可参与动作，待其自述再判。）, @SnsorXbt（个人/CM号，替@AlienatedRH宣布OG/GTD免费mint，但非项目官号自述，只列观察。）, @inscribenow_io（该账号是 2023 年起成立的 Ordinals 发射台，属于已知老项目；近期没有新的 mint 或预售线索，仅可列为 watch。）, @xlayer（该账号有 0 条推文，没有简介和官网，只有 @coinop_tape 的 watch link 提到它；官方账号没有发布任何消息，因此只能列为观察。）
- reject (19): @NineEligible（行情/ETF资金流与鲸鱼转账播报号，自称Orbinum大使，非项目官方号也无参与入口。）, @Taitdoe（个人号，仅发布Grok Bot Teams概念演示与大使闲聊，非项目官号。）, @justwaitbih（低关注个人号，仅有转推与贴Solana合约地址、Skynet叙事，无官号预告。）, @FreshAlpha_（喊单/抽奖型KOL号，推文是pump.fun代币call与撒钱活动，非项目官号。）, @am_kyrian（个人NFT爱好者号，唯一原创是旧号被封后的迁移说明，无项目内容。）, @AgentBotega（行业评论类账号，长文分析AI Agent支付成本，非项目官号也无参与入口。）, @RealCashpig（其StreetHood与AI_SlopRH藏品已在OpenSea上线并mint中，属已上线项目，非极早期。）, @perptools（DEXTools 官方永续合约 DEX，已上线且 Season 2 进行中，非极早期打新机会。）, @Divert_Security（网络安全反击侦察平台，属企业安全基础设施，非加密打新项目。）, @crypto_ninjas（加密新闻与研究媒体号，只做内容报道，没有代币或打新机会。）, @Dog_Planet_ERC（2021 年起的成熟 NFT 与多代币生态（DP、DPC、DPS），项目已发币并有游戏玩法，不是极早期项目。）, @DogiDrc20（DOGI 已于 2023 年发行并运行 DAO，属于已发币老项目。）, @EverValueCoin（$EVA 已发行流通，项目主打比特币矿场收益，属于已发币老项目。）, @ApyPulsePro（DeFi 收益率与 TVL 数据解读内容号，既不发行代币，也没有打新活动。）, @DocumentingPRL（Pearl（prlnet）的第三方数据内容号，并非项目官号；而且挖矿与代币已经运行到第 33 周。）, @cruelhandeth（个人账号（Ink 团队成员），发布观点与日常内容，并非项目官号，也没有发行。）, @mempoolsurfer（这是个人开发者账号，并非项目官方账号；hyperdrive 属于基础设施工具，因此不是打新对象。）, @xing8047（这是 Tape 游戏推广者的个人账号，发布拉新返佣和充值招募内容，带邀请链接，不是项目官方账号。）, @EMPEROR158519（这是自称加密分析师的个人账号（TapeOut 社区成员），内容多为社区宣传和转发；没有官方 mint 预告，也没有官网或参与入口。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3126)：ufNext=1498, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['挖矿']
