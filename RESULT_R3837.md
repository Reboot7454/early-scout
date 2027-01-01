# RESULT R3837

- 时间：2027-01-02 07:01 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 138（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 62）
- GetXAPI: balance_total 104.513 -> 104.502 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2761 -> 2811 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=26 nonNft=24 | keywordSentToDs=21 | nonKwSentToDs=10 (probed=41)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=1 | dsFallback=false
- docsSynced: true (candidates=384, bytes=3002404)

## 新收录 (1 张)

- crazymines｜Crazy Mines｜@CrazyMines_｜打新｜focus:false｜links.x=https://x.com/CrazyMines_｜BNB Chain 极早期 P2E 扫雷项目官号，公开 waitlist 并招募 NFT 白名单合作，仍可参与。

## 观察 / 拒绝

- watch (1): @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 极早期X Layer发射台，官号宣布已上线主网且仍可参与，符合发射台收录）
- reject (29): @kus_inaa（个人 NFT 收藏/space 主持号，仅转述他人项目（Doo Doo、THE UNNAMED）预告，非项目官号。）, @NPC_68（链上 alpha/空投分析个人号，内容为对 @metricxyz 等第三方项目的分析，无自有项目预告。）, @lone13z（中文个人号，记录 AI 副业/抖音小游戏，与加密打新无关。）, @AgentDrop（0 推文、无简介、无官网的空号，无任何项目定位或官号预告，无法建卡。）, @0xNakita（个人 Social Mining 写作者，内容为 DAO Labs 教程与咖啡随笔，无自有项目预告。）, @MKrupper13630（个人工程师号，发布的是已开源的 AI Agent Office 工具，非加密早期发行项目。）, @nftpricefloor（2021 年起的成熟 NFT 数据聚合/交易平台，老项目改版，非极早期打新。）, @jicapal（个人闲聊号，内容为 AI 与吐槽，无任何项目或打新要素。）, @pinkpillco（2018 年起的内容/媒体品牌号，仅发新年口号，无新发行或可参与窗口。）, @Treggs6（个人KOL号，非项目官号，无新项目预告）, @ZKProofport（ZK隐私基础设施项目，非打新/发射台，已上线运行）, @DogiDrc20（2023年老项目DRC20代币，已发币上线）, @luciaprotocol（已发币$LCI并开启空投Season1，TGE Q1 2027，非极早期）, @kaleidoswap（RGB/Bitcoin DEX已上线主网，成熟项目非极早期）, @LiquidiumFi（已上线成熟借贷协议，年借贷$5.83M，非极早期）, @sonsofsatoshi0（Bitcoin Ordinals NFT项目，无新mint预告，非打新）, @iruletrenches（个人交易员KOL号，非项目官号）, @GIWA_by_Upbit（Upbit官方L2基础设施，主网未上线但非打新/发射台，属基础设施）, @HQuarterma43504（账号内容为历史/政治/人类学闲聊，与加密打新无关，非项目官号。）, @xeriscoin（已自建主网并达百万区块、上架钱包，属已上线老项目，非极早期。）, @MatthewChang（工业自动化/机器人公司创始人个人号，与加密打新无关。）, @scout_sensei（0 推文、0 关注，无任何项目预告或链上信息，无法验证。）, @EMPEROR158519（TapeOut 生态 KOL/转推号，非项目官号，且 TapeOut 已上线。）, @kanesy0x（AI 工具/GitHub 资源分享个人号，与加密打新无关。）, @0xbrys（投资人/播客主持人个人号，仅评论 GIWA，非项目官号。）, @xing8047（TapeOut 生态个人 KOL，仅转推，非项目官号。）, @0x_in4nn（TapeOut/BEM 生态个人号，仅转推，非项目官号。）, @uncommongoods_（DMT-NAT 已发币上线并有多矿池分发，属老项目，非极早期。）, @cryptolution101（该账号是 2009 年注册的老牌 YouTuber/链上分析师，推文多为向社区喊单 $DOG 代币及转发新闻快讯，属于个人 KOL/媒体号，并非极早期可参与的项目官号。）
- 404/失效 (1): @https
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3838)：ufNext=2811, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['GO盘']
