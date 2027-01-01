# RESULT R3838

- 时间：2027-01-02 07:31 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 140（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 104.46 -> 104.449 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2811 -> 2861 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=42 nonNft=36 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=40)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=381, bytes=2997583)

## 新收录 (1 张)

- afterglowmarket｜Afterglow｜@AfterglowMarket｜台子/Meme｜focus:false｜links.x=https://x.com/AfterglowMarket｜极早期Solana后量子发射台官号，已发CA且持续预告launch

## 观察 / 拒绝

- watch (2): @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 极早期X Layer/DogeOS发射台官号，testnet开放且持续预告launch）, @GIWA_by_Upbit（GIWA 是 Upbit 旗下 OP Stack 链官方账号，主网尚未上线、测试网仍可参与，但官号未公布任何 mint、预售、空投或白名单细则，暂列观察。）
- reject (31): @kus_inaa（NFT收藏者/主持类KOL，仅转述他人项目预告，非项目官号）, @NPC_68（空投/链上alpha分析KOL，内容为对已上线项目的分析，非项目官号）, @lone13z（个人AI副业记录号，与加密打新无关）, @AgentDrop（0推文空壳账号，无任何项目信息）, @oslopraiz（NFT爱好者个人号，内容为闲聊与转述他人mint，非项目官号）, @Twinspalace（WL/空投信息聚合号，转述他人项目，非项目官号）, @MKrupper13630（个人工程师号，发布开源AI工具Agent Office，非加密打新项目）, @nftpricefloor（成熟NFT数据聚合平台，非极早期项目）, @jicapal（个人闲聊号，无项目预告）, @pinkpillco（内容/市场媒体号，非项目官号，无打新预告）, @Treggs6（个人号，非项目官号，无新项目预告）, @DogiDrc20（已发币上线老项目（2023年DRC20），非极早期）, @luciaprotocol（已发币并进入TGE/空投阶段，非极早期）, @amiasmg（个人号（QED合伙人），非项目官号）, @kaleidoswap（已上线主网产品（浏览器扩展1.0），非极早期）, @SentX_io（2022年已上线NFT市场/发射台，非极早期）, @QEDInvestors（VC机构官号，非项目打新）, @LiquidiumFi（已上线借贷产品（2025年），非极早期）, @Bakxys（LayerZero CBO 个人号，仅转发和观点，ATLAS 已上线，没有可参与的打新窗口。）, @sonsofsatoshi0（2024 年 Bitcoin Ordinals 项目，最后一条推文停留在 06-02 的品牌宣传，没有 mint 或 waitlist 窗口，不能确认是否仍可参与。）, @LayerZero_Labs（LayerZero 官方关联账号，$ZRO 已发行上线，不属于新收录范围。）, @blakecduncan（Alchemy 工程师个人号，发布的是技术观点和经验分享，没有项目预告或可参与窗口。）, @LoopScale（Solana 借贷协议 Loopscale 已上线多个产品和金库，属于成熟老项目，并非极早期。）, @HalseyHuth（Halsey Huth 个人号，内容是 Moonpay、PayBox 产品进展与行业评论，没有新资产发行，也没有参与窗口。）, @PayBox（PayBox 是已经上线的 AI Agent 钱包产品，拥有 4.5 万关注量，并已接入 Claude、ChatGPT 和 Grok，关注度较高，且没有 mint 或空投窗口。）, @kleffew94（个人号（x402 合著者、前 Coinbase 和 Replit），发布的是行业观点，并非项目官号，也没有任何可参与的发行。）, @caleb_banister（LayerZero 联合创始人的个人号，原创推文很少，最近的动态停留在 1 月，没有项目预告或参与窗口。）, @arilitan（前 LayerZero COO 个人号，近一年没有实质项目预告，也没有任何参与窗口。）, @omniriskio（AI 风控情报类数据产品，官号仅发观点长文，无任何 mint、预售、空投或代币预告，属基础设施而非打新标的。）, @cruelhandeth（Ink Foundation 团队成员个人号，不是项目官方账号，Ink 主网已上线，并非早期；无 mint、白名单或参与入口。）, @iruletrenches（交易员个人 KOL 号，48k 粉丝，高频晒单、喊单并评论 X Layer，并非项目官方账号，无 mint 或参与入口。）
- 404/失效 (2): @https, @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3839)：ufNext=2861, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['Elysium']
