# RESULT R2862

- 时间：2026-12-12 17:31 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 150（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 4.342 -> 4.183 | spendUsdEst≈0.1480
- smartFollow: {"calls": 18, "newHits": 4, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 766 -> 816 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=58 nonNft=50 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=55)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=430, bytes=3009598)

## 新收录 (1 张)

- hodlquizapp｜hodlquiz｜@hodlquizapp｜挖矿｜focus:false｜links.x=https://x.com/hodlquizapp｜官号已开放 waitlist，并预告上线时赠送 3 个月 Premium，项目处于极早期且仍可参与，符合新收录门槛。

## 观察 / 拒绝

- watch (4): @galenlowkey（创始人个人号预告高杠杆永续合约产品，属DeFi基础设施，缺官号与参与入口）, @0xEnki_（本人是 marketdotpad 创始人的个人账号，项目 v3 已上线并跑了两个月，不算极早期，也不是项目官号发布的新开盘预告。）, @Dogepay_DRC20（DRC-20 项目 $DPAY 早已发币，近期只有狗链的测试网钱包与 mint 市场更新，不算极早期打新，暂列观察。）, @ZeroKnownHQ（Robinhood Chain上极早期代币安全检测工具，官号提到$ZKN v2将经自有工厂发行但无时间与参与入口，暂列观察。）
- reject (29): @0x50484244（个人AI研究/硬件工程号，无打新或可参与发售）, @dev_jodee（Solana基金会工程师个人号，基础设施话题）, @katherine1ee（OpenAI研究员个人号，学术招聘与会议内容）, @Hector001X（个人NFT玩家，仅参与第三方Tosheez白名单）, @morenatiyahh（模特创意人个人生活号，与加密无关）, @yaowenjiaozi_（KOL/社区CM个人号，转发游戏与空投资讯）, @CalypsoMeme（Meme币$CALYPSO已上线Solana并有DEX池，属已发币）, @IMDK312（个人交易员/研究KOL，喊单小市值币）, @ittaia（学术研究者个人号，哈希签名科普）, @BreathOfEstova（像素 MMORPG 游戏，公测 Alpha 已开放，属于游戏类，按规则不收。）, @crypto_ninjas（加密新闻媒体号，只做资讯搬运，没有项目自身可参与的内容。）, @playcambria（$RSGP 已经发行上线并能交易，项目已过极早期，而且属于游戏类。）, @rwaperp（RWA 永续合约平台已上线运营，目前已进入 reduce-only 阶段，无法开新仓，并非极早期打新项目。）, @lakzonevn（第三方每日 mint 日历聚合号，并非项目官号自身发布的预告，不建卡。）, @LayerZero_Labs（LayerZero Labs 官方号，只有 2 条推文，内容是增持 ZRO 的公告，没有打新或铸造可以参与。）, @caleb_banister（LayerZero 联合创始人的个人账号，内容是日常闲聊，不是项目官号预告。）, @arilitan（个人号（前LayerZero COO），仅转推与闲聊，无任何项目预告或可参与入口。）, @amiasmg（QED投资人个人号，内容为金融科技观点，与打新无关。）, @QEDInvestors（老牌风投机构官号，只发行业报告与播客，不收。）, @Bakxys（LayerZero高管个人号，ATLAS已上线运营，非极早期可参与项目。）, @blakecduncan（Alchemy工程师个人号，讨论后量子签名与政策，无项目预告。）, @LoopScale（Solana借贷协议已上线运营并历经安全事件，属老项目非极早期打新。）, @HalseyHuth（Moonpay/PayBox团队成员个人号，内容为AI工具观察，无发行预告。）, @PayBox（AI Agent钱包产品已在iOS/Android/Web全量上线，属成熟产品非极早期打新。）, @flarememecoins（Flare生态资讯/数据解读账号，非项目方发行主体，无可参与标的。）, @omniriskio（风险情报分析类产品号，只有泛泛而谈的行情推文，既无代币发行也无早期参与入口，不属于极早期打新对象。）, @YikunChen1983（香港身份、GPT测试、BEM打卡等混合内容的个人KOL号，不是项目官号，也没有可参与的打新动作。）, @btc1668899（以TapeOut生态速览、游戏与交易观点为主的个人布道号，不是项目官方账号，也无早期参与入口。）, @cellframenet（2018年即上线的老牌公链项目，代币已流通，节点已多版本迭代，不属于极早期可参与对象。）
- 404/失效 (1): @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R2863)：ufNext=816, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['GO盘']
