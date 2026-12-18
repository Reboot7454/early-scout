# RESULT R3155

- 时间：2026-12-18 20:59 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 44（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 0、五核心栏 KW 0、Mentions 0 + 候选复核 20）
- GetXAPI: balance_total 132.108 -> 132.064 | spendUsdEst≈0.0420
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2948 -> 2998 (kept=50)
- laneReads: {"LayerZero": false, "Tape/电路": false, "GIWA": false, "DogeEVM": false, "BTC": false, "Starknet": false, "kwCore_打新": false, "kwCore_挖矿": false, "kwCore_台子/Meme": false, "kwCore_CAS20": false, "kwCore_GO盘": false, "kwCore_Elysium": false}
- keywordPromoted=0 nonNft=0 | keywordSentToDs=0 | nonKwSentToDs=10 (probed=14)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 | dsFallback=false
- docsSynced: true (candidates=432, bytes=2936860)

## 新收录 (1 张)

- lootghostnft｜LootGhost｜@LootGhostNFT｜打新｜focus:false｜links.x=https://x.com/LootGhostNFT｜项目官号成立于2025-01、仅10条推文且仅1粉丝，官号明确宣布13件原创链上像素作品已上线、免费mint（自付gas），符合“官号+极早期+仍可参与”两条门槛。

## 观察 / 拒绝

- watch (0): 无
- reject (9): @mhizzy_bby（个人号自称Web3女孩，发帖仅为Gm/Gn日常互动，无项目方发布的打新或开盘预告。）, @LeeJacobs（LongJourneyVC合伙人的个人账号，内容是VC理念与人物叙述，没有项目方的代币或mint预告。）, @H1G3GMGN（个人KOL开源GMGN钱包提醒插件，自认非官方，无项目代币或打新预告。）, @btcbigshort（中文交易博主个人号，发帖是行情观点与心态，所谓coming soon指比特币价位，并非项目发币预告。）, @0xStorm（个人号推广已上线pump.fun迷因币并宣称不卖持续买入，属已发币项目喊单，不符合极早期未开盘要求。）, @ThalexGlobal（2020年成立的成熟加密期权期货交易所官号，内容为交易策略与产品说明，不属于极早期打新。）, @HyperionDeFi（美股上市Hyperliquid DeFi公司（$HYPD），已公布三季报与回购，属已上线老项目，非极早期。）, @ScalpingX（自动化行情播报与信号KOL号，内容为TradFi/币种清算图与挂单，无项目mint或打新预告。）, @omarmsimon（SpaceX/xAI员工个人号，内容为Grok Bot工作流分享，与加密项目打新无关。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3156)：ufNext=2998, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['挖矿']
