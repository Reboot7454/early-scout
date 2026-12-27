# RESULT R3575

- 时间：2026-12-27 18:16 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 136（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 62）
- GetXAPI: balance_total 112.82 -> 112.815 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 1, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2129 -> 2179 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=28 nonNft=28 | keywordSentToDs=21 | nonKwSentToDs=10 (probed=39)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=1 | dsFallback=false
- docsSynced: true (candidates=398, bytes=2974750)

## 新收录 (1 张)

- xonklaunchpad｜XONK｜@XonkLaunchpad｜台子/Meme｜focus:false｜links.x=https://x.com/XonkLaunchpad｜X Layer 上永续发射台今日刚上线、官号极新(仅 3 条推)且可立即部署代币/开多空市场，极早期且仍可参与。

## 观察 / 拒绝

- watch (1): @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: DogeOS(Chikyū) 上的模块化代币发射台，官号自宣测试网全面开放、可创建交易代币，极早期且仍可参与。）
- reject (29): @zkpawky（Doodles 社区个人号，日常闲聊，无任何项目或代币发射预告。）, @minocraft_app（Web3 挖矿 P2E 游戏已正式上线并运行分池，游戏类不收。）, @Prius633372（NFT 合作经理类 KOL 本人账号，内容是转发抽奖和替他人分发名额。）, @Topic_0x（NFT 圈个人号，内容是抽奖、吐槽与转推，无自有项目发射。）, @LQDmanzana（LQDM 平台代币已在以太坊上线流通，现只做合规科普，属已发币项目。）, @therealturch（Stripe 加密卡业务负责人个人号，内容为餐饮清单与职业动态。）, @Money_1Dollar（Solana 上已运行两年多的老 meme 币 $1，仅做行情喊单，非新盘。）, @KarstenPalmer（个人开发者账号，做 AI 字体与 humanizer 项目，与链上打新无关。）, @FardeemM（个人账号，讨论 AI agent 与工程实践，无项目官号或发射预告。）, @ArcanusNetwork（隐私通信基础设施项目（VPN/手机/邮件），当前仅推进 Arc 资助申请，无代币或 mint 预告。）, @paskywallet（钱包产品已上线且 bio 已附 $Pasky(…pump)合约，属已发币的基础设施，非极早期打新。）, @voutwallet（比特币 RGB 钱包/发射台产品已在主网运行，属基础设施，非极早期。）, @unseendotmoney（代币已流通并回购销毁 5.5% 供应，隐私交易产品已上线运行，属已发币项目。）, @EaglyFi（Hyperliquid 上自营交易平台已上线运营并收费，非极早期打新标的。）, @epayelysium（$EPAY 已在 Uniswap v4 上线交易并公布 CA，属已发币上线项目。）, @upochtech（bio 已附代币 CA、AI 代理产品在 Robinhood Chain 主网运行，属已发币基础设施。）, @USDDecentralize（USDD 为成熟超额抵押稳定币，跨 TRON/ETH/BNB 已大规模流通，老项目。）, @MeteoraEco（Meteora 生态官方大号(2024、粉丝 1.8 万)，属成熟发射台生态，非极早期。）, @BitGoldKnight（个人KOL号，仅转发/评论 TapeOut 生态内容，非项目官号）, @maksimmoon（个人号，DogeOS 生态游戏 DOGE MOON 已上线，非极早期新项目）, @Ingalandia（个人号，Starknet 生态评论/科普，无项目发行）, @EMPEROR158519（个人号，TapeOut 生态评论/转推，非项目官号）, @xing8047（个人号，TapeOut 生态转推/闲聊，无项目）, @0x_in4nn（个人号，TapeOut 生态宣传/转推，非项目官号）, @TokyoFuturo（已发币上线（CA 已公布），链上城市/游戏类，非极早期打新）, @Lansfordlive（已发币（CA 已公布）且为 AI 服务/收益路由基础设施，非打新）, @longbowlend（借贷协议基础设施，非打新/发射台，且已上线）, @tradewithSeer（agentic 交易/预测市场产品已上线，非极早期打新）, @ClaudeusApp（Robinhood Chain 上的套利引擎/工具类产品，已上线运行，非极早期可参与打新项目，且属基础设施工具。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3576)：ufNext=2179, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['挖矿']
