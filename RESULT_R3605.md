# RESULT R3605

- 时间：2026-12-28 09:15 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 157（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 112.105 -> 112.105 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 2, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 512 -> 562 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=47 nonNft=45 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=57)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=421, bytes=3010489)

## 新收录 (2 张)

- rushcat-sol｜RUSHCAT｜@rushcat_sol｜台子/Meme｜focus:false｜links.x=https://x.com/rushcat_sol｜极早期Solana meme官号，仅2条推文即发布RUSH预告与官网，仍可参与。
- pickprojectfun｜pick｜@pickprojectFUN｜打新｜focus:false｜links.x=https://x.com/pickprojectFUN｜极早期官号（tw13/fwing0），$pick/$RUSH空投进行中，仍可参与。

## 观察 / 拒绝

- watch (1): @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 它是 DogeOS 生态的极早期代币发射台，测试网已全面开放，仍可参与创建和交易代币，符合官号项目极早期可参与标准。）
- reject (31): @cloudnerdx（个人BD/KOL号，内容为观点与$LNQ社区宣传，非项目官号。）, @thelastwalle（Solana多人生存游戏，游戏类项目按规则不收。）, @kingxnclaiir（个人KOL/CM号，内容为日常闲聊与NFT，非项目官号。）, @saltkingdoms（Solana全链策略游戏，游戏类项目按规则不收。）, @valhist（个人builder/KOL号，内容为社区活动与预告，非项目官号。）, @Seawin_eth（个人KOL号，内容为NFT mint点评与行情，非项目官号。）, @BaseBario（Base生态已上线项目（bariOS/BAES），非极早期新项目。）, @panik_eth（个人builder号，内容为bariOS/BAES生态与个人观点，非极早期新项目官号。）, @orbiodotso（私密 AI 聊天与 API 产品已经上线运行，并非加密打新或早期发射项目。）, @satflow（2023 年即上线的 Ordinals 借贷与交易平台，已进入成熟运营，非早期打新。）, @extendedapp（XTEN 代币已发行，永续合约 DEX 也已上线运营，属于成熟项目。）, @ord_net（它已经是完整上线的 Ordinals 收藏与拍卖市场，并非极早期待参与的项目。）, @Ordinal_io（2023 年起运营的 Ordinals 市场，近期无新发行动作，已是老项目。）, @superalesha（这是个人 AI 与技术博主账号，并非项目官方打新号。）, @trygamma（这是 2021 年起的比特币创作者发射平台，已经成熟运营，非早期打新。）, @612ceros（这是比特币行情分析 KOL 账号，并非项目官方，无打新或发射预告。）, @TapeO（这是个人账号，只有一条无意义推文，没有项目定位或官网，也没有官方预告。）, @lifofifo（该号为 Ordinals 交易平台 ◉RD（ord.net）创始人个人号，平台已上线运营多年，不属于极早期新项目官号。）, @CreatorBitcoin（该号为 Ordinals 老收藏家个人号，反复宣传需「DM for access」的 Ordinal app 与 ordinal.io，非公开可参与的极早期项目。）, @D2_Finance（D2 Finance 自 2023 年运行至今的链上多策略衍生品基金，产品成熟并已发币，非极早期项目。）, @_itzsammy（个人号，只发社会与税制议题言论，与加密打新无关。）, @ShadooowOnX（内容剪辑/搬运 KOL 号，转载访谈片段并与 @liveframe 合作，无自有可参与项目。）, @mycbtc（个人 KOL 号每日打卡宣传已上线交易的 TapeOut/$BEM，非项目官号且已发币。）, @maksimmoon（个人开发者号，其 DOGE MOON 为已运行在 DogeOS Chikyū 测试网的链游，游戏类不收。）, @juancruzeth（CryptoPunk 与早期数字艺术收藏家个人号，讨论艺术史与策展，无打新项目线索。）, @oxrio_（AI 内容创作者号，转述已上线交易的 TapeOut/TAPELIQUID/$TAPE，非项目官号。）, @adil_xbt（访谈剪辑号，搬运 CZ 与 @notthreadguy 访谈片段，无自有项目或发行入口。）, @bitcoin2themars（个人KOL号（火星人Ryan），仅宣发已运行的 TapeOut/BEM 生态，非任何新项目官方号、无自身极早期可参与首发。）, @FamKien（个人分析号，讨论 Base 发射台与市场叙事，未发布自有项目官号预告或可参与首发。）, @Riyad_X1（社区运营/KOL 个人号，内容为 TapeOut、TAPELIQUID 二手播报，非项目官方且相关项目已上线。）, @SkewTrade（为已上线的交易型产品官号（0HTE 指数交易、积分与推荐返佣），成立于 2025 年，无新代币首发或极早期可参与 mint。）
- 404/失效 (1): @paperstrateg
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3606)：ufNext=562, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['挖矿']
