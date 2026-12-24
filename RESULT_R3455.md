# RESULT R3455

- 时间：2026-12-25 06:16 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 154（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 114.892 -> 114.892 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 1, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2363 -> 2413 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=40 nonNft=37 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=54)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=421, bytes=2985859)

## 新收录 (1 张)

- veyrinxyz｜Veyrin｜@veyrinxyz｜打新｜focus:false｜links.x=https://x.com/veyrinxyz｜官号 2026-12-23 刚建、仅 1 条推文即宣布 Veyrin 上线并明确「Token is coming soon，合约将在此公布」，属极早期且仍可参与的官号预告。

## 观察 / 拒绝

- watch (2): @SUPERQURVE（2026-12-24 新建、0 推文 0 关注，无任何官号预告可核实；列观察下轮重判。）, @mefta_（TapeMind电路验证项目，但已上线原型且无新发行预告）
- reject (31): @open_intel_fdn（AI 政策非营利组织，官号明确声明无任何代币计划，非打新项目。）, @deepenfi（$DEEPEN 已上线并交易 46 小时（6206 笔、758 持有者），属已发币项目，非极早期。）, @glu_sol（Meteora DLMM LP 个人实盘日志号（印尼语 KOL），无项目方预告或一级机会。）, @Kurtaku21（NFT 艺术家个人号，作品已在 OpenSea 铸造过，非极早期新发行。）, @a_barman_（AskSurplus 联创个人号，做 AI 推理路由基础设施，非代币发行/打新。）, @tomsheffie（Looply CTO 个人号，B2B AI 冷邮件 SaaS，与加密打新无关。）, @favejohn_（纯个人生活/情感类 KOL 号，无任何项目官方信息或发行动作。）, @goldsmols（20 条全部为转推、0 条官号原创，无任何项目立场或预告可核实。）, @FalcoDuDee（体育/球迷个人号（Jets 相关），唯一原创为告别帖，与加密打新无关。）, @EtchytheAlpaca（Etchy发射台吉祥物Meme币，已于10月上线，非极早期新项目。）, @DogiDrc20（2023年首个DRC20代币，老项目已上线，不符合新收录门槛。）, @zodl_app（Zcash官方移动钱包，属于基础设施且老项目，非打新。）, @ApexRisingio（多链DEX与发射台，$APEX已上线，属于老项目非极早期。）, @kaepora（密码学专家个人账号，非项目官方号，不涉及新代币打新。）, @commonwarexyz（加密基础设施项目，推文仅链接无打新预告，基础设施不收。）, @Dialectic_Group（加密基金/公司，非新代币打新项目，属于老项目。）, @hryhorii77（个人账号，建设afterbook，非项目官方号且无打新预告。）, @PairSync（配对交易数据服务，非打新项目，无代币发行预告。）, @Etch（传统软件设计公司，与加密打新无关，非项目官方号。）, @Rocket_Swap_（已上线运营的DEX，非极早期打新项目）, @rooqtrade（已发币$ROOQ并上线交易，属老项目）, @CNSpaceflight（航天新闻媒体号，非加密打新项目）, @BigSm41708（个人号，反复刷pump.fun meme币推广）, @Cokobar（活动策划公司号，与加密打新无关）, @notveloxcity（个人号，自称deploy钱包，非项目官号）, @wildalps（摄影师个人号，NFT作品非打新项目）, @AstroForge（太空采矿公司，非加密打新项目）, @Avimanyutwt（个人号，内容为日常与AI闲聊，无项目发行）, @ai2humannetwork（A2H 代币已于 4 个多月前在 Base 上线流通（base:0xc46c…），目前无新 mint/预售等打新事件。）, @EMPEROR158519（个人/社区 KOL 号，仅转发 TapeOut 生态资讯与 AVE 红包活动，无自有项目官号预告或打新。）, @HODLonAnubis（$HODL 已是 Anubis 链上流通的社区 meme 币，当前仅为持有者日常宣传，无 mint/预售等新的可参与事件。）
- 404/失效 (2): @twinlockfun, @floatd
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3456)：ufNext=2413, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['挖矿']
