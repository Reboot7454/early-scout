# RESULT R3761

- 时间：2026-12-31 17:01 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 147（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 108.565 -> 108.56 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2078 -> 2128 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=76 nonNft=71 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=47)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=400, bytes=3005704)

## 新收录 (3 张)

- privatelayerxyz｜Private Layer｜@PrivateLayerxyz｜打新｜focus:false｜links.x=https://x.com/PrivateLayerxyz｜极早期官号（tw=1、fwing=4），有独立官网与产品定位，Discord alpha-1 捕获，属 X Layer 隐私支付打新。
- qevydotmoney｜Qevy｜@Qevydotmoney｜台子/Meme｜focus:false｜links.x=https://x.com/Qevydotmoney｜X Layer 抗量子发射台，官号活跃且已开源、执行回购，属极早期发射台可参与。
- ravenaneth｜GRIM GRINZ｜@ravenaneth｜打新｜focus:false｜links.x=https://x.com/ravenaneth｜官号公布 GRIM GRINZ 2,500 个免费 mint，1/6 16:00 UTC 开盘，OG/allowlist 仍可参与，极早期

## 观察 / 拒绝

- watch (1): @turretobelisk（命中基础设施/Marketplace 规则兜底转 watch | DS原判: X Layer 上 Uniswap v4 发射台，官号极早期（tw=3、fwing=1），Discord alpha-1 捕获，仍可参与。）
- reject (30): @0xnag1（个人 KOL/交易员账号，非项目官号，无打新或发射台属性。）, @spark888（个人 KOL/行情评论账号，非项目官号，无打新属性。）, @Franky7（个人 KOL/交易员账号，非项目官号，无打新属性。）, @MMMusol（个人 AI/宏观内容账号，非项目官号，无打新属性。）, @bibisister0508（个人 KOL/社区账号，非项目官号，无打新属性。）, @sr_faucet（已发币上线（Solana pump 合约）的 meme 项目，非极早期未开盘。）, @RunningJarvis（个人/娱乐性 AI 账号，无项目产品与打新属性。）, @Treggs6（个人KOL号，讨论Launch to Seed与行业观点，非项目官号且无自身可参与打新）, @caissonone（X Layer发射台已上线运营，83个代币已发、$ONE已发币，属已上线老项目）, @tudum（0推文、无官网无定位，无任何项目信息）, @luciaprotocol（营销基础设施项目，已开启空投Season 1并公布TGE Q1 2027，属已发币/老项目）, @StarknetBro（Starknet社区KOL号，仅发meme图与口号，非项目官号）, @keepitKrocco（NFT角色号，官号自述尚未launch，仅日常meme内容，无具体可参与打新）, @leftclickbuynft（NFT艺术家个人号，日常收藏内容，非项目官号且无打新）, @newgodev（安全研究员个人号，开源工具与审计内容，非项目官号）, @StarkMoustache（$STACHE已发币上线，属已发币项目，非极早期）, @trapdaddyvoss（艺术家个人号，RXPUNKS为个人NFT项目且无明确可参与mint钟点，非极早期官号）, @antseed（AI 推理市场，$ANTS 已上线运行，并已投票 AIP-8 质押规则，不是极早期打新项目）, @DefinitiveFi（2022 年成立的跨链订单交易平台，Flash API、Boost Crew 都已上线，不是极早期项目）, @noir_wallet（Zcash 系隐私多签钱包已经发布 v2.3.2，有融资，没有打新或开盘预告）, @InfronAI（AI 推理 API 服务已经商用运行，没有代币发行或开盘预告）, @repponet（$REPPO 已流通，回购销毁并准备迁移到 Robinhood 链，不是极早期项目）, @hinokisecurity（安全漏洞研究或情报账号，没有项目代币发行或 mint）, @refuselessai（无审查 AI API 已经商业化定价运营，没有代币或 mint 预告）, @crowllmapi（LLM API 聚合平台已经运营并售卖套餐，没有打新或开盘）, @kitaniai（无审查 AI API 已运营并参与 Bittensor SN132 子网燃烧，没有新发行或 mint）, @zksecurityXYZ（安全审计与研发公司（ZKP/MPC/FHE/PQC），属基础设施服务商，无代币发行、无 mint 或空投等打新动作。）, @Oathbreakerai（无审查大模型 API 服务商，属 AI 基础设施，无代币、无 mint/白名单预告，不在收录范围。）, @0xTugg（个人开发者账号，内容是日常闲聊与对 pair.fund/GIWA 的个人观点，非项目官方号，按规则不收个人号。）, @uncensoredlabs0（无审查 AI API 服务商（GLM/DeepSeek 兼容接口），属 AI 基础设施，已有付费产品，无代币或 mint 预告。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3762)：ufNext=2128, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['台子/Meme']
