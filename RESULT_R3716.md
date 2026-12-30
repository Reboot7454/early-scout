# RESULT R3716

- 时间：2026-12-30 18:16 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 152（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 109.213 -> 109.209 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 2, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2945 -> 2995 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=77 nonNft=73 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=52)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: flash(thinking=True) empty/unparsed (finish=stop) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=450, bytes=3065920)

## 新收录 (1 张)

- dotgent｜Dotgent｜@Dotgent_｜打新｜focus:false｜links.x=https://x.com/Dotgent_｜极早期官号（tw=3、fwing=1），官号自发布 waitlist open 与 GTD 席位，仍可参与

## 观察 / 拒绝

- watch (5): @HumanBehindArt（2026-12-23 新建号、0 推文，仅有独立官网与定位「Keep art human」，官号自己还没发任何 Mint/白名单预告，暂列观察，等官号发声后重判。）, @luciaprotocol（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 官号自曝 Pre-TGE 空投与 Season 1 活动进行中、Closed Beta 可申请加入、TGE 定于 Q1 2027，仍可参与且处发行前极早期。）, @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: DogeOS 上的极早期代币发射平台官号自证 testnet 已全面开放、可创建并交易代币，仍可参与，满足官方推特+极早期两条。）, @auralaunchorg（命中基础设施/Marketplace 规则兜底转 watch | DS原判: LitVM 上的极早期募资/发射基础设施官号，公测开放仍可参与，官号 12-28 亲自预告「主网临近」，符合新门槛两条。）, @FX100Perp（AladdinDAO 系永续台，公开测试网已运行 20 周、120k+ 钱包与百亿美元量级，非极早期；未见代币发行/白名单预告，列 watch 下轮复看。）
- reject (28): @davidvenegas（个人创始人号，内容为招聘与生活吐槽，无任何代币/打新预告）, @itszach（VeryAI CEO 个人号，内容为创业感悟与招聘，无代币发行预告）, @vickkypure（KOL 吐槽号，仅转推与闲聊，无项目官号预告）, @justsaksss（KOL 抽奖号，为他人项目做 WL 抽奖，自身非项目官号）, @Qromerolauro（个人开发者号，讨论 agent 工具，无代币/打新预告）, @Jeetius（交易 KOL 晒单号，非项目官号，无自有 mint）, @INKpawnFi（Ink 上 NFT 借贷协议已上线并已发币 $PAWN，属已上线老项目）, @JJChai（个人投资/商业评论号，内容为股票与宏观，无加密打新）, @gillbatess（机器人硬件项目创始人号，已发币 $LAMPORT/$INSTAR，非打新）, @leftclickbuynft（成熟 NFT 艺术家个人号（16k 粉、2 万推），无任何新项目或 Mint 预告，非打新标的。）, @nadoHQ（Ink 上已上线永续/现货交易台（Kraken 团队），产品运行中，非极早期可参与打新。）, @Treggs6（个人 KOL 号，仅为 Seedplex/Launch to Seed 做第三方宣传，非项目官方号，也无自身打新。）, @amiasmg（QED Investors 合伙人个人号，内容为 fintech/VC 观点，非常规打新项目。）, @OnChainGm（水质/任务聚合工具站（28k 粉），已上线多链 faucet 与桥聚合，非极早期打新项目。）, @MintFable（为第三方 NFT 项目做 GTD/白名单抽奖的社群号，自身不是发行方，也不存在可参与的新发。）, @tydroHQ（Ink 上 Aave 驱动借贷市场，TVL 已达 10 亿美元并接入 Kraken Pro，成熟上线产品。）, @QEDInvestors（全球 fintech 风投机构官号，发布行业研究，非打新/发行项目。）, @Karlsen_Labs（主网 $KLS 已运行约三年的 PoW 项目，推文为节点升级与生态例行更新，非极早期新收录。）, @Bakxys（LayerZero Labs CBO 的个人号，内容为公司/合作背书，非项目官号且无新发行动作。）, @LayerZero_Labs（LayerZero Labs 公司号，仅发 $ZRO 增持公告，项目已发币上线、体量成熟，非极早期。）, @blakecduncan（个人号（Alchemy 工程师，前 ZeroDev），发技术观点与以太坊升级讨论，无项目发行动作。）, @LoopScale（已上线并运行多款金库与借贷市场的成熟 DeFi 协议，多方集成与 TVL 披露，非极早期新收录。）, @HalseyHuth（个人号（Moonpay/Paybox 建设者、Superteam Ranger），内容为 x402 与 AI 产品观察，非项目官号。）, @Quotrons404（ERC-404 系列已铸造完毕并在 OpenSea 二级流通（2 ETH 级成交），mint 已结束，非仍可参与的极早期。）, @PayBox（AI Agent 钱包与支付卡已成熟商用，非打新/未开盘项目，属基础设施不收。）, @NFTX_（2020 年即上线并已发币的老牌 NFT 流动性协议，非极早期打新。）, @kleffew94（个人 KOL/开发者号，聊 x402 与 agent 界面，无项目方打新动作。）, @0xOBSlDlAN（个人资讯KOL号，仅搬运宏观与行情 recap，无项目官号预告。）
- 404/失效 (1): @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3717)：ufNext=2995, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['台子/Meme']
