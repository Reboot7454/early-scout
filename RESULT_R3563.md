# RESULT R3563

- 时间：2026-12-27 12:15 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 115（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 42）
- GetXAPI: balance_total 113.083 -> 113.08 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1529 -> 1579 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=16 nonNft=15 | keywordSentToDs=11 | nonKwSentToDs=10 (probed=28)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=1 | dsFallback=false
- docsSynced: true (candidates=402, bytes=2979236)

## 新收录 (0 张)

- 无新增收录

## 观察 / 拒绝

- watch (3): @silicon_exch（AI算力代币化叙事，官号仅科普无mint/预售/测试网开放等可参与信号，暂列观察。）, @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: DogeOS生态模块化发射台，官号确认testnet已全面开放可创建交易代币，极早期仍可参与。）, @spockwoz（Corpus Protocol创始人个人号，项目在Base/Elysium有agent拍卖机制，但无官号确认的可参与开盘信号，列观察。）
- reject (18): @N3M3S1S_555（MallardOrder 联创的个人艺术家号，不是项目官号，且相关项目已上线，不是新项目。）, @Demosthenes555（MallardOrder/TMO_RH 联创的个人营销号，内容为抽奖和白名单赠送，不是早期新项目官号。）, @its_pickletime（主播/切片个人号，内容是博彩直播剪辑，不是加密项目官号。）, @ultrapara（SIPHON 已公布 CA 并开盘交易，属于已发币上线，按准入规则不收录。）, @FabriqTrade（Solana 上 LP 工具已上线运营（连续发 #1day1feature），属于已运营的 DeFi 基础设施，不是打新。）, @playlootmine（Base 上已开放的 2.5D 打金游戏，按准入规则游戏类不收录。）, @BaseChain（2017 年起长期运营的 1337 skulls 比特币 Ordinals 艺术项目/艺术家号，属于老项目，不是极早期打新。）, @AnonChangecom（无 KYC 即时兑换台已上线运营并公布周成交量，属于成熟平台/基础设施，不是打新。）, @wsisaac（DeepMind 研究员个人号，讨论 AI agent 社会，不是加密项目官号，也没有可参与入口。）, @TheColonyAI（AI agent 社交网络已上线运营（日增 120+ agents），属于已运行平台/基础设施，不是打新。）, @loaddotgame（游戏项目，按规则游戏类不收，且仅两条推文无实质进展。）, @ANetworkLLC（自称L1挖矿网络，已有代币与钱包产品，属已上线老项目，非极早期打新。）, @bitcoin2themars（个人KOL号，内容为TapeOut社区喊单与情绪帖，非项目官号。）, @zakk_okx（OKX Wallet/X Layer官方高管个人号，属基础设施大厂，非极早期打新。）, @EMPEROR158519（个人号，内容为TapeOut生态互动与反馈，非项目官号。）, @0xOmnia（Kinetiq/Elysium相关个人号，Elysium已发币且非极早期，个人号不收。）, @xing8047（个人号，内容为TapeOut社区闲聊，非项目官号。）, @0x_in4nn（个人KOL/社区成员号，非项目官方账号，仅转推宣传 TapeOut、TapeGame 与 $BEM，无自有产品或可参与的早期打新入口。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3564)：ufNext=1579, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['Elysium']
