# RESULT R3843

- 时间：2027-01-02 10:03 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 138（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 60）
- GetXAPI: balance_total 104.157 -> 104.144 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 3061 -> 3111 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=27 nonNft=25 | keywordSentToDs=20 | nonKwSentToDs=10 (probed=42)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 | dsFallback=false
- docsSynced: true (candidates=378, bytes=2994980)

## 新收录 (0 张)

- 无新增收录

## 观察 / 拒绝

- watch (1): @Twinspalace（第三方 WL 与打新线索汇总号，持续播报别家 free mint、WL，但自身不是项目官方，先列入观察。）
- reject (29): @kus_inaa（个人 NFT 收藏/领讲 Space 的 KOL 号，只是转述别人的 mint 预告，不是项目自己的官号。）, @NPC_68（空投/链上分析类的个人 KOL，只讨论已有的 @metricxyz 积分，没有新官号或早期发行。）, @lone13z（中文个人号，记录 AI 副业和抖音小游戏变现，与加密打新无关。）, @AgentDrop（这个号没有任何推文、官网和项目定位，只是空壳，不足以按极早期官号收录。）, @oslopraiz（个人 NFT 玩家号，内容多为闲聊，并替 @FROGLINGS 做推广，不是项目官号。）, @ATLASDegens（Ink 链上的 NFT 已在 10 月 mint 完并 sold out，属于已上线项目，不符合「仍可参与」。）, @KazzYuzaNFT（个人 KOL、交易社群（@Lurk_Labs）号，转发别家发行并做风险博弈，不是项目官号。）, @jicapal（只有 2 条原创推文的个人号，内容零散，没有项目、官网或任何发行信息。）, @pinkpillco（市场与文化内容媒体号，只有跨年文案，没有 mint、预售或 whitelist 这类早期参与入口。）, @Treggs6（个人号，内容为投资观点与项目推广，非项目官号，无新项目预告。）, @ZKProofport（ZK 隐私基础设施项目，属基础设施类，按规则不收。）, @DogiDrc20（已发币上线多年的 DRC20 老项目，非极早期。）, @tardotfun（$TAR 已发币并在 DEX Screener 上线，属已上线项目。）, @luciaprotocol（已发币并有 TGE 计划与空投活动，属已上线项目。）, @kaleidoswap（已上线主网产品与扩展，属成熟项目，非极早期。）, @LiquidiumFi（已上线运营的借贷协议，属成熟项目。）, @sonsofsatoshi0（Ordinals 老项目，长期无新动作，非极早期。）, @GIWA_by_Upbit（Upbit 官方 L2 基础设施，主网未上线，属基础设施类不收。）, @kpk_io（已运营多年的资产管理平台，属成熟项目。）, @EMPEROR158519（这是 TapeOut 生态的个人开发者账号，主要推广已上线的 Fusebox 和 TapeTape，没有新 mint 或白名单可供参与，因此不属于项目官方新发行。）, @ChadSamson__（这是美国新闻主播的个人号，发布政治、宗教内容，与加密打新无关，只是因名字被误标进打新。）, @DennisFurrer（他个人发布并推广 PvP 永续合约产品 Arena，属于被直接排除的 perp 类型项目，同时该账号是个人号，不是项目官方号。）, @xing8047（这是 TapeOut 的粉丝或 KOL 个人号，只转发内容并发布短链，没有项目官方预告，也没有可参与的发行。）, @scout_sensei（这是面向产品曝光或投票榜单的 Web2 目录站，0 推文、极低关注，与加密打新无关。）, @0xbrys（他是 KOL 或个人博主，发布 GIWA 上线教学与观点，不是项目官方账号，也没有可参与的具体发行或白名单。）, @0x_in4nn（这是社区或个人账号，主要推广已发行的 $BEM 与 TapeOut，属于已上线代币的推广，不是新发行。）, @gmk_julie（这是纯生活或家庭内容账号，涉及烘焙和育儿，与加密毫无关系，因名字被误抓。）, @uncommongoods_（这是 DMT-NAT（$NAT）推广号，但 $NAT 已经发行，且蜘蛛矿池和币安鱼池等矿池已经开始向矿工分发，属于已上线资产，不再是早期可参与的新发行。）, @cryptolution101（这是 YouTuber 或链上分析师媒体号，主要发 $DOG 行情和新闻，不是项目官方账号，也没有新发行。）
- 404/失效 (1): @https
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3844)：ufNext=3111, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['Elysium']
