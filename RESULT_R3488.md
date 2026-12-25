# RESULT R3488

- 时间：2026-12-25 22:46 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 146（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 114.504 -> 114.497 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 2, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 896 -> 946 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=54 nonNft=54 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=46)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=414, bytes=2982507)

## 新收录 (1 张)

- diamondzshadom｜Diamond zChain｜@DiamondzShadoM｜打新｜focus:false｜links.x=https://x.com/DiamondzShadoM｜官号极早期、免费生成式NFT（1000只狗drop1，仍可免费mint）且在跑Robinhood Chain AI篮子，仍可参与

## 观察 / 拒绝

- watch (3): @GiggleLearning（全新账号(粉丝11、关注0、推文0)，由Discord的 alpha-1 频道捕获，但没有官网、没有生物信息，也没有任何预告推文，暂时无法确认项目定位，先列入观察名单，等候补充后复核）, @1XDEGENX（账号创建于2026-12-15，粉丝135、关注3、推文1，由Discord的 alpha-1 频道捕获；但没有发布任何内容，也没有官网，bio只写自己是Founder @x039panda，暂时无法核实是否是项目官方账号）, @redactpad（隐私发射台项目、定位明确且极早期，但官号0推文、无官网与任何预告，暂列观察）
- reject (30): @yogchill_（2017年老号个人账号，发的是玩梗视频，没有项目或打新内容）, @William_Blake（1517 Fund合伙人的个人号，谈的是风投哲学和科研，不是代币项目）, @ayoolag60（个人KOL或玩家账号，在帮别人转推GTD名额抽奖，并不是项目官方账号）, @YumiC001（个人生活照账号，发的是宠物、旅行之类的照片，没有任何加密项目内容）, @jonasciplickas（Scale VP投资人个人号，发的是零散随想，没有代币或发行预告）, @jcspinell（CollabFund GP个人号，内容是风投评论和转发，不是项目官方账号）, @RyanMWexler（SignalFire投资人的个人号，内容是关于AI和招聘的观点，与打新无关）, @arpanpunyani（Garuda VC创始合伙人的个人号，内容是投资组合公司的融资新闻，不是代币首发项目）, @mintmeproject（2018年成立的老交易所/发币平台，已上线运营多年，非极早期项目。）, @MaestroBots（2021年成立的成熟交易机器人平台，已上线多链产品，非极早期。）, @unseendotmoney（隐私交易基础设施，已上线多市场与跨链桥，属基础设施非打新。）, @orxyne（代币索引API/MCP服务器，属基础设施工具，非打新项目。）, @amiasmg（QED投资人个人号，非项目官号，无打新内容。）, @deadpouule（Hookit平台创始人个人号，项目已上线发币，非极早期打新。）, @xploralx（Mine-to-Earn手游已上线应用商店并已发XPLX代币，属游戏非打新。）, @dokivaxyz（代币评分/检测工具，属基础设施分析工具，非打新项目。）, @QEDInvestors（老牌VC机构官号，非项目发行方，无打新内容。）, @Zibitechfun（后量子安全基础设施，属基础设施类，非打新项目。）, @Bakxys（LayerZero CBO 的个人号，转发为主，属已成熟项目高管个人号，非新项目打新）, @donordotcharity（该项目已上线发币（$DONOR 已在交易、12小时募资2万美元），不满足“仍可参与”早期阶段）, @clanker_world（Clanker 为 Base 上成熟发射台，2024年即上线且粉丝量巨大，非早期项目）, @LayerZero_Labs（LayerZero Labs 官方实体号，成立已久且仅2条回购公告类推文，非新项目）, @Hannah_juzi（中文个人交易/行情KOL号，非项目官方，属个人号不收）, @RealFinOfficial（REAL L1 项目 $ASSET 已于4月上线、主网定2027，属已发币成熟项目非早期）, @blakecduncan（Alchemy 工程师个人号，行业讨论为主，非项目官方）, @LoopScale（Loopscale 为 Solana 成熟借贷协议，多产品已上线运营，属老项目非打新）, @HalseyHuth（个人号，PayBox 创始人，内容为 x402、MCP 等 AI 话题评论与转发，无新项目预告或 mint/预售信息，不收）, @PayBox（AI Agent 钱包产品，已在 iOS/Android/Desktop/Web 公开上线，属已发布老产品且无 mint/预售/代币首发预告，不收）, @kleffew94（个人号（x402 联合作者、前 Coinbase/Replit 运营），内容为产品观察与转发，无项目首发或 mint 预告）, @caleb_banister（LayerZero Labs 联合创始人个人号，仅零星互动与表情回复，无任何新项目首发/打新/预售信息）
- 404/失效 (1): @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3489)：ufNext=946, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['Elysium']
