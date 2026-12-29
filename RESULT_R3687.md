# RESULT R3687

- 时间：2026-12-30 03:46 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 148（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 109.666 -> 109.653 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 2, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1495 -> 1545 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=38 nonNft=35 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=48)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=446, bytes=3056164)

## 新收录 (0 张)

- 无新增收录

## 观察 / 拒绝

- watch (3): @TheDeep_xyz（该账号是 Ink 上的单币 LP 自动化协议，仍可存入并累积积分，但官号没有宣布发行、TGE 或白名单，而且最新推文停留在 04-30，动态明显停滞，因此只能列为观察。）, @bsentrylauncher（该账号是 Ink 上的 memecoin 官号，但 12-30 02:19 已宣布 live、公布合约地址并完成空投，属于已经发币上线，按门槛不上卡，只能列入观察。）, @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: DogeOS 上极早期代币发射台，官号确认 testnet 开放、仍可参与，属发射台类）
- reject (31): @CryptoSupport7（该账号是营销与上币代理服务商，不是项目方官号，其内容都是替客户做推广的报价和案例，没有可参与的新发行事项。）, @_joe_harris_（该账号是 Alloy Robotics 创始人的个人号，讨论 AI 机器人行业观点，与加密打新无关，也没有代币或白名单动作。）, @clonkapp（该账号是 AI agent 软件产品号，已官宣 available now 上线，但没有代币、mint 或白名单等加密打新动作，而且推文数超过 10，不符合极早期纯媒体预热的例外。）, @BiaLos（该账号是 NFT 创作者与 KOL 的个人号，内容都是个人动态、他项目背书和已结束的 mint 感想，不是项目官方打新账号。）, @AmbitiousTuu（该账号是粉丝数不到 100 的个人号，19 条推文中 16 条为转推；原创内容只是填写他人的白名单、Seed 申请和排队链接，没有自有项目。）, @Ox_pms（该账号虽然名为 protocol，但 22 条推文中 17 条为转推，原创内容主要是替 @BrokeApeNFT 做名额抽奖分发，实际是 KOL 个人号，没有自有发行。）, @Nishat20907456（该账号是个人空投/白名单抽奖号，原创内容都是替 @Cosmizzu、@hoodapesociety、@TheShonenSaga 做抽奖，没有自有项目或发行。）, @everygen（该账号是 AI 创意视频工具的产品官号，内容都是剪辑教程与生成示例，没有任何代币、mint、白名单或等待名单等加密打新动作，因此不属于本雷达。）, @yourfriendSOMMI（KOL/YouTube 博主，内容为行情观点与新闻评论，非项目官号）, @Treggs6（个人号，讨论代币经济与 Launch to Seed 观点，非项目官号）, @SlateAgent（$SLATE 已通过 Montra 免费上线并开放交易，属已发币项目）, @OnChainGm（多链 faucet/桥接聚合工具，属基础设施，非打新项目）, @CrusherHODL（个人分析师号，转发为主，讨论 PulseChain/HEX，非项目官号）, @Sizu_meme（Sui 上 NFT 发射台/游戏，已运营较久且非极早期新发射）, @luciaprotocol（已进行 Season 1 空投与 Pre-TGE，TGE 定于 2027 Q1，非极早期未开盘）, @CryptoCoffee369（个人 KOL 号，PulseChain 内容为主，非项目官号）, @ZeroScanNet（LayerZero Zero 链区块浏览器，属基础设施，非打新项目）, @Peplord（个人KOL号，非项目官方推特，且内容为已上线多年的 PulseChain 行情/梗图，不属极早期新项目。）, @LibertySwapFi（项目官网号但已成熟运营（2025年上线、8万推文、$PCOCK 已发、$FUN 属既有平台新代币），不满足极早期、仍可参与的新收录门槛。）, @iamphil123（个人言论号（PulseChain/政治吐槽），非任何项目官方推特，无早期发行信息。）, @dogdamassa（$DOG 社区推广号，$DOG（DOG•GO•TO•THE•MOON）早已上线且 mint 关闭，非可参与早期项目。）, @ianai_lab（个人内容号，做 $DOG 科普与行情记录，非项目官方推特且代币已上线。）, @TangoTango（全为转推的个人 $DOG 喊单号，无官号预告、非极早期参与机会。）, @Jova_Beta（个人 $DOG 喊单号，所推 $DOG 早已上线，不符合极早期、仍可参与的新收录门槛。）, @BMCryptoSwe（个人数据/科普号，仅统计 DOG•GO•TO•THE•MOON 持有人数等，非项目官号、无早期机会。）, @etherfuse（已成熟 RWA 项目（Stellar 稳定债、墨西哥虚拟账户已上线、多轮融资），不属极早期可参与新盘。）, @Simon7394466717（个人号推广 @tapeupio/#TapeOut 并贴邀请码，非项目官方推特，且项目 PoB 已在运行、非极早期。）, @ALGO_BRO（Algorand 生态新闻/KOL 号，仅转述 TxnLab 等第三方产品与 BlackRock 报告，非自身极早期可参与项目官号。）, @payward（Kraken 母公司老牌机构推 xPO 私募股权代币化，属合规大户产品，非极早期仍可参与的打新。）, @RadhaStirling（个人律师/引渡专家号，谈 Richard Heart 与欧洲司法，与加密项目发行无关。）, @AstraCoreGlobal（多链钱包基础设施官号，只转发第三方 $CALLDOG 白名单与上线，且非极早期项目。）
- 404/失效 (1): @CryptoCoffee36
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3688)：ufNext=1545, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['GO盘']
