# RESULT R3762

- 时间：2026-12-31 17:31 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 140（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 108.535 -> 108.531 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2128 -> 2178 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=79 nonNft=74 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=40)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=400, bytes=3005386)

## 新收录 (2 张)

- culturepunkshq｜CulturePunks｜@culturepunksHQ｜打新｜focus:false｜links.x=https://x.com/culturepunksHQ｜官号自宣以太坊 Free mint、无白名单先到先得、Opening soon，仍可参与，符合新收录门槛
- keepitkrocco｜Krocco｜@keepitKrocco｜打新｜focus:false｜links.x=https://x.com/keepitKrocco｜官号简介明示Krocco尚未发行，并提醒假合集，属官号自述极早期预热，无钟点仍收录。

## 观察 / 拒绝

- watch (4): @turretobelisk（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 官号极早期（3 推/60 粉/1 关注），自有官网，X Layer 上 Uniswap v4 无许可发币发射台，官号已发文预告可参与）, @caissonone（X Layer发射台已正式运行（已发行83个代币、自有$ONE已发行），不符合未开盘或仍可参与的要求，转观察。）, @luciaprotocol（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 官号正开放PRE-TGE空投Season1与闭测申请，TGE计划2027 Q1，属极早期且仍可参与。）, @nonfungilbearts（该账号是刚建 3 天的极早期艺术项目官号，但 0 条推文、没有官网，也没有官方 mint/白名单预告，仅在 bio 提到 Ink 链与 $NFA，因此先列入 watch，不建卡。）
- reject (28): @PaXiniTech（官方推文已宣布 $PAXINI 在 X Layer 上线并公布 CA，属已发币上线，按规则不收）, @EliasAMurphy（个人占位号（简介为防冒充并已迁移），时间线 0 推，无项目或打新内容）, @0xnag1（个人 KOL 号，内容为行情段子与他人抽奖，无自身项目发新或 mint 预告）, @spark888（个人交易随笔 KOL 号，讨论打狗体感与交易所合规，无项目公告或 mint）, @Franky7（个人交易员/评论号，推文为赛事、抽奖与社群活动，无自身项目发新）, @MMMusol（个人 AI/宏观博主，推文为年度感悟与 AI 工作流教程，无项目公告）, @bibisister0508（个人 KOL/钱包大使号，推文为年末互动与项目感谢，无自身项目发新或 mint）, @sr_faucet（Solana 代币已上线并发 CA、自称近 6 万持币，非极早期也非未开盘，按规则不收）, @Treggs6（个人KOL账号，只发表行业观点，既非项目官号，也无项目预告或参与入口。）, @StarknetBro（Starknet社群或个人品牌账号，仅发图片与口号式短句，无项目预告，也无参与入口。）, @tudum（8粉、0推文、无简介的空号，没有任何可核实的项目信息。）, @amiasmg（QED合伙人个人号，内容为金融科技或投资观点转发，无任何项目预告。）, @StarkMoustache（$STACHE已在Starknet发行82天，并运作贴纸等社区活动，属已上线meme，不再收录。）, @Tokenized99（Pi与手机挖矿推广KOL号，内容为邀请码拉新，非项目官方号。）, @QEDInvestors（QED风投机构官号，发布行业报告与投资观点，并非打新项目。）, @trapdaddyvoss（该账号是拥有 43k 粉丝、有 11 万条推文的老牌艺术家个人号，并非项目官方账号；RXPUNKS 免费 mint 只是口头示意，没有独立官号预告，也没有确定时间，因此按规则不收个人号。）, @Bakxys（该账号是 LayerZero CBO 的个人号，内容为 ATLAS 已上线与行业观点，没有新的极早期 mint/白名单预告，因此按个人号规则不收。）, @LayerZero_Labs（该账号是 LayerZero 官方账号，ZRO 已发币上线，属于老项目；近期仅公告从市场增持 $10m ZRO，没有新打新动作，因此不收。）, @blakecduncan（该账号是 Alchemy 开发者的个人号，内容为智能账户、AI 代理与以太坊技术讨论，没有项目官方 mint 或白名单预告，因此个人号不收。）, @InfronAI（该账号是 AI 推理 API 基础设施公司的账号，500+ 模型服务已运营，属于基础设施类，没有代币或打新动作，因此不收。）, @hinokisecurity（该账号是网络安全产品账号，日常发布 CVE 漏洞解读，属于基础设施或媒体类，没有代币或早期打新计划，因此不收。）, @LoopScale（该账号是 Solana 借贷协议 Loopscale，产品与金库已长期运行并上线合作资产，属于老项目，没有新代币发行预告，因此不收。）, @refuselessai（该账号是无审查 AI API 服务商，模型与定价已上线运营，属于基础设施类，没有代币或早期 mint 动作，因此不收。）, @HalseyHuth（该账号是 Moonpay/Paybox 成员的个人号，内容为 x402、AI 代理与生态点评，没有项目官方 mint 或白名单预告，因此个人号不收。）, @crowllmapi（AI 模型 API 聚合服务，产品已上线运营，非打新、无代币发行或 mint 预告。）, @PayBox（面向 AI Agent 的钱包产品，全端已上线成熟基础设，非极早期打新。）, @kitaniai（无审查模型推理 API，已有营收并向 Bittensor 子网烧币，产品已上线。）, @newgodev（个人安全研究员账号，开源开发工具分享，个人号不收。）
- 404/失效 (1): @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3763)：ufNext=2178, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['GO盘']
