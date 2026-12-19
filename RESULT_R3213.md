# RESULT R3213

- 时间：2026-12-20 01:59 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 88（SmartFollow 17、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 0、五核心栏 KW 3、Mentions 2 + 候选复核 42）
- GetXAPI: balance_total 127.966 -> 127.868 | spendUsdEst≈0.0860
- smartFollow: {"calls": 17, "newHits": 1, "errors": 1}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2731 -> 2781 (kept=50)
- laneReads: {"LayerZero": false, "Tape/电路": false, "GIWA": false, "DogeEVM": false, "BTC": false, "Starknet": false, "kwCore_打新": false, "kwCore_挖矿": true, "kwCore_台子/Meme": false, "kwCore_CAS20": false, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=20 nonNft=20 | keywordSentToDs=12 | nonKwSentToDs=9 (probed=35)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=1 | dsFallback=false
- docsSynced: true (candidates=416, bytes=2942904)

## 新收录 (1 张)

- fairmint-dev｜Fair.Mint｜@FairMint_Dev｜台子/Meme｜focus:false｜links.x=https://x.com/FairMint_Dev｜官号自己发预告称抗量子发射台即将上线（Now Loading 视频、“即将启程”），属极早期仍可参与，非“无钟点”故不排除。

## 观察 / 拒绝

- watch (2): @spockwoz（这是Corpus创始人的个人账号，项目官方账号为@corpus_protocol；内容多为产品思考和链上分析，个人号不建新卡。）, @corpus_protocol（官方账号，并且已在Elysium有具体部署（59个代理在运行，开放第三方接入），但这是代理工作区类产品，没有mint、预售或白名单，暂入观察。）
- reject (18): @Octos_official（GameFi 基础设施项目，产品与积分体系已上线、路线图推进中，属游戏/基础设施类，不收录。）, @0xsubugatai（个人号（Kraken Pro 链上负责人），非项目官方账号。）, @cigsafterr_（KOL 个人号，内容为第三方项目 GTD 抽奖与白名单转述，非项目官方号。）, @UseArtisan（消费级加密账单支付产品，已对美国居民开放公测并已上线，无代币/打新标的。）, @launchsumi（发射台已正式上线并已发 $SUMI 代币（首夜成交 6.99 万美元），不属极早期未开盘。）, @joycesticks（个人号（ResearchHub 联合创始人），内容为科研众筹讨论，非项目官方打新号。）, @GiacomoFenzi（个人号（EPFL 博士生 / Anthropic 研究者），发布论文与技术内容，非项目官号。）, @saprmarks（个人号（Anthropic 可扩展监督负责人），内容为 AI 安全政策观点，非项目官号。）, @parano1d_chain（抗量子 PoW L1 已发币上线并在多家交易所交易，非极早期未开盘挖矿机会。）, @Sei（账号2007年注册、bio明确写“Not Crypto related”，有0条原创、20条全为转推，属于名字相同，不是项目官方账号。）, @ohalo（这是农业生物科技公司（自花授粉杏仁、抗病草莓），内容与链上打新无关。）, @nairaprop（这是尼日利亚CFD和合成品自营交易商的市场促销内容，既不是链上项目，也不是打新发射。）, @SoftSyncAI（这是AI CRM软件产品（Product Hunt发布、SaaS订阅），与加密打新无关。）, @speeddialtv（这是科技访谈播客（YouTube和Spotify节目，由De'Longhi赞助），没有链上项目或打新内容。）, @xing8047（这是Tape游戏推广KOL的个人账号，内容含充值进群和经销商招募推广，个人号不收录。）, @EMPEROR158519（这是TapeOut社区KOL的个人账号，以转发和社区宣传为主，不是项目官方账号，也没有打新入口。）, @celinehaverstad（这是SoftSync AI联合创始人的个人账号，内容为AI CRM产品上线宣传，不是加密项目。）, @xlayer（该官号无任何推文、无简介、仅58粉且来自第三方WatchLink，无法确认官方项目或其任何早期动作，不满足收录条件。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3214)：ufNext=2781, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['Elysium']
