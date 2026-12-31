# RESULT R3767

- 时间：2026-12-31 20:02 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 148（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 108.466 -> 108.464 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2378 -> 2428 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=44 nonNft=38 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=48)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=389, bytes=2992349)

## 新收录 (0 张)

- 无新增收录

## 观察 / 拒绝

- watch (4): @Muppetsink（极早期项目官号（2026-12-28 建号、fwing 11）有独立官网 muppets.ink，但 0 条推文、无官号自身预告，暂列观察待其发声再定。）, @Treggs6（Seedplex 发射台相关个人号，官号未发布明确可参与的早期开盘预告。）, @swarmiumio（命中基础设施/Marketplace 规则兜底转 watch | DS原判: Elysium 测试网 AI agent swarm 基础设施，官号明确部署 Elysium 且仍处极早期可参与。）, @sphrNFT（仅为 NONE 项目团队成员的个人创作者号，非项目官号；NONE mint day 已开跑，仅列观察）
- reject (30): @cocohearts（个人研究者号，Bio 为 oai/mit 履历，推文均为观点与短链，无任何项目方预告或可参与入口。）, @MichaelSpyder_（非洲旅行博主个人号（gofund 众筹），内容为边境行程记录，与加密打新无关。）, @morganstanley72（刷码/参与型个人号，反复贴同一 0x 地址与邀请码，仅转第三方 @playthecrypt，非项目官号。）, @Morkiexyz（与前一条同一模板的刷码号（同款短链与地址复读），个人参与号而非项目官号。）, @vikthorityy（个人号仅转发/参与 @BlockBondETH 免费白名单等第三方活动，自称『I was here』，非项目官方推特。）, @spark888（中文 KOL/交易吐槽号（3.7 万推），内容为行情复盘与交易所评价，无自有项目或打新预告。）, @Franky7（个人交易/评论员号（Bio 自述 Gambler & Ponzi），内容为体育、AI、活动转帖，无自有项目。）, @MMMusol（个人 AI/宏观创作者号（creao.ai 个人页、@SWUFEBA 创始人），内容为 AI 用法与长文，无项目或发行。）, @bibisister0508（中文社区 KOL/大使号（BitgetWallet Card VIP、自称 build @bibi_foundation），内容为合作方年度致谢与抽奖，无自有发行。）, @PoW_Odie（ZKAS 已上线主网并流通，属老项目/挖矿KOL，非极早期打新。）, @StarknetBro（Starknet 社区 meme/内容号，无项目方早期开盘或参与信号。）, @ZKas_X（ZKAS 已上线主网并集成钱包，属已发币老项目。）, @luciaprotocol（已开启 Season1 空投并公布 TGE Q1 2027，属已进入发币流程项目，非极早期。）, @bestinslotxyz（BRC20/BRC2.0 老牌基础设施团队，非极早期打新。）, @StarkMoustache（$STACHE 已在 Pumpfun 上线交易，属已发币 meme 项目。）, @DohmFinance（DOHM 已完成 Bonding 并临近主网，属已进入发币流程项目。）, @antseed（Antseed 已上线代币 ANTS 并有质押与 AIP 治理，属已发币项目。）, @Ducatstable（主网已于 12-16 上线并大规模开放金库与奖励计划，属已上线老项目，非极早期打新）, @DefinitiveFi（2022 年起的成熟跨链高级委托交易平台，已被 OpenSea/Matcha 等集成，非极早期新项目）, @noir_wallet（隐私钱包产品已上线 v2.3.2 并有 YZi Labs 背书，属基础设施成熟产品而非极早期打新）, @repponet（$REPPO 已发币并有回购销毁与迁移计划，ARR 千万级，属已发币老项目）, @AnubisLayer1（主网 4 月已上线、链上交易 2.89 亿笔、DEX 量全球第 15，属成熟公链非极早期）, @Astraluna66（中文 KOL/占卜师个人号，仅发观点与 OKX 活动，非项目官方推特）, @MrQin_BTC（链上研究者/KOL 个人号，推广既有协议 FX，非新项目官方号）, @Steam_Diary123（内容创作者个人号，主打科普与返现邀请码，非项目官方推特）, @misaENFP（OKX 品牌经理兼 KOL 个人号，活动运营号而非项目官号）, @covetrade（cove 是已上线的 Telegram/扩展交易机器人（含 Derive 期权与 X Layer/Unichain 直买），变现产品已跑通，非极早期、无 mint/白名单等可参与入口。）, @kpk_io（KPK(karpatkey) 为运营多年的机构级链上资管方，本次仅预告首个期权金库「coming soon」，属产品迭代而非极早期发射或可参与打新。）, @StarknetDegenz（以转推为主的 Starknet 社区/喊单号，$DEGENZ 系 10 月已上线 meme 币并「reviving」，非极早期项目且已可自由交易。）, @mfanyu17（个人 KOL/行情评论号（BTC/SOL/ZEC 观点与活动贴），无自建项目、无 mint/预售/白名单，不属任何收录类目。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3768)：ufNext=2428, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['GO盘']
