# RESULT R3607

- 时间：2026-12-28 10:16 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 157（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 66）
- GetXAPI: balance_total 112.084 -> 112.08 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 612 -> 662 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=49 nonNft=45 | keywordSentToDs=23 | nonKwSentToDs=10 (probed=58)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=3 | dsFallback=false
- docsSynced: true (candidates=422, bytes=3011917)

## 新收录 (2 张)

- equity-q｜EquityQ｜@Equity_Q｜台子/Meme｜focus:false｜links.x=https://x.com/Equity_Q｜X Layer 极早期发射台官号，连发预热并宣布 12-28 主网上线，仍可参与
- zommexapp｜Zommex｜@zommexapp｜台子/Meme｜focus:false｜links.x=https://x.com/zommexapp｜官号建号仅 2 天、极早期且产品刚上线（meme 期权买卖/行权/转售实盘演示），仍可参与，按极早期官号收录。

## 观察 / 拒绝

- watch (4): @cc0_mon（NFT系列已上线OpenSea，仅持有者免费claim，非新打新）, @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: DogeOS 生态模块化发射台，Chikyū 测试网 12-26 全量开放，极早期仍可参与）, @EsseyMarkets（Sui testnet 极早期私贷协议官号日更，但无 mint/预售/白名单参与入口，暂列观察）, @OfficialAINFT（极早期官号但 0 推文、无官网无参与入口，也无任何官方预告或产品线索，暂只能列观察。）
- reject (27): @BaseBario（已上线运营的Base生态项目，非极早期打新，且属游戏类）, @panik_eth（个人号，非项目官号）, @vellbright（游戏类项目，已上线可玩，按规则游戏不收）, @mysolworld（游戏/社交虚拟世界类，按规则游戏不收）, @aerholdgame（游戏类项目，按规则游戏不收）, @colonythegame（游戏类项目，按规则游戏不收）, @1206Devisjim（个人生活号，非项目官号）, @dealignai（AI基础设施/研究类账号，非打新项目）, @Lenium_Capital（资金/自营交易台类，非极早期打新项目）, @satflow（2023 年老牌 Ordinals 交易/借贷平台，产品早已 live 且发过 $QBT，非极早期打新）, @extendedapp（成熟 perp DEX，XTEN 已发币并有销毁与签名窗口，属已上线项目）, @ord_net（◉RD Ordinals 市场已上线运营、日更成交帖，非极早期新打新）, @Ordinal_io（2023 年老 Ordinals 收藏平台，最后更新在 8 月，已上线非极早期）, @superalesha（个人 KOL/开发者号，做 AI 模型与 demo，非项目官方打新）, @trygamma（2021 年 Gamma.io，Bitcoin 老牌 launchpad/市场，已成熟上线）, @612ceros（Binance 联盟 KOL 行情分析号，非项目官方）, @lifofifo（这是 ord.net/◉RD 联合创始人的个人号，项目已成熟运营，非新打新标的。）, @CreatorBitcoin（Ordinals Planets 创作者个人号，只推 DM 邀请制内部 app，非公开打新。）, @D2_Finance（链上衍生品基金已运行三年，金库有锁仓期，无早鸟 mint 或预售可参与。）, @Riowgmi（内容是加密信息图、榜单的 KOL 号，非项目官方号，无打新。）, @_itzsammy（个人号只发政治社会议题，与加密项目或打新无关。）, @ShadooowOnX（内容搬运视频，采访片段（Ft. @counterpartytv），是个人号，非项目官号。）, @bitcoin2themars（中文 KOL 个人号，仅发观点与 TapeOut 社区宣传，无官号项目/mint。）, @maksimmoon（个人号仅推已上线的 DOGE MOON 游戏，属游戏类，不收。）, @adil_xbt（个人 KOL 剪辑号，只搬运 CZ 访谈片段，无任何自有项目或打新动作。）, @EMPEROR158519（TapeOut 社区成员个人号，发的是自己设想的 TapeWiki Quest 点子，非官方项目号。）, @xing8047（中文个人号，自我介绍 TapeOut 信徒，原创仅两条生活吐槽，其余全为转推。）
- 404/失效 (3): @https, @givalaunchpad, @paperstrateg
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3608)：ufNext=662, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['GO盘']
