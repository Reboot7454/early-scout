# RESULT R3796

- 时间：2027-01-01 10:31 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 144（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 107.85 -> 107.848 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 711 -> 761 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=46 nonNft=42 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=44)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=391, bytes=3000514)

## 新收录 (0 张)

- 无新增收录

## 观察 / 拒绝

- watch (2): @luciaprotocol（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 官号明确PRE TGE空投进行中、TGE定于2027 Q1，仍可参与，属极早期打新。）, @omniriskio（这是新注册的 AI 加密风控情报官号，只有鲸鱼与流动性风险科普，没有 mint、预售或候补名单预告，暂列观察。）
- reject (32): @BearGrizzzy（个人号+空投链接刷屏，非项目官号，无自有打新或发射台。）, @GeneralWeigs（个人NFT大使号，仅转评他人项目，无自有项目或预告。）, @Digtownxyz（极早期Solana挖矿游戏官号，但属游戏且已发币上线DEX，按规则不收。）, @ashleywolf（开源社区个人号，非加密项目官号，无打新线索。）, @collectible（个人交易员/返佣号，仅讨论Pumpfun喊单，非项目官号。）, @Phil_Holland（个人AI从业者号，内容为Grok及个人App，非加密打新项目。）, @coleJJ3（韩国AI创作者个人号，非加密项目官号。）, @alexandrafted（个人加密KOL号，生活/合作推文，无自有项目预告。）, @dougen_btc（Ordinals收藏者个人号，OrdsBot为既有工具，非极早期打新。）, @nft_brewer（个人交易评论号，讨论他人meme/数据项目，非项目官号。）, @leftclickbuynft（成熟NFT艺术家/项目方，已发多期作品与代币，非极早期新项目。）, @lean（无任何推文、无官网、无项目信息，无法验证为真实项目官号。）, @Treggs6（个人号，讨论Launch to Seed理念与个人观点，非项目官号。）, @amiasmg（QED投资人个人号，内容为传统金融/VC观点，非加密打新项目。）, @sonsofsatoshi0（Bitcoin Ordinals艺术项目，已上线运营，非极早期可参与打新。）, @mrru5s3ll（个人开发者号，内容为AI/游戏/工具应用，非加密打新项目。）, @QEDInvestors（传统VC机构官号，内容为金融科技投资观点，非加密打新项目。）, @hashdex（加密ETF/指数基金发行商，成熟机构，非极早期打新项目。）, @Bakxys（LayerZero Labs高管个人号，内容为ATLAS等已上线产品，非极早期打新。）, @LayerZero_Labs（项目已发行 ZRO 并上线，属于老项目；官号只有 2 条关于回购的推文，没有任何新盘或候补等参与渠道。）, @blakecduncan（这是 Alchemy 工程师的个人号，只分享智能账户、后量子等技术观点，没有项目官号预告或可参与动作。）, @LoopScale（这是 Solana 链上的借贷协议，多个金库已经正式运营，没有新的发行、空投或候补预告，属于成熟老项目。）, @HalseyHuth（这是 PayBox/MoonPay 团队成员的账号，内容为 AI 支付行业观点和业绩复盘，没有新项目的官号预告。）, @PayBox（AI Agent 钱包已在 iOS、Android、桌面端和 Web 正式上线，运营成熟，却没有 TGE、候补名单或 mint 预告，所以不属于极早期打新。）, @kleffew94（这是前 Coinbase/Replit 员工的个人号，只讨论 Agent 交互形态与评估，没有项目发盘预告。）, @caleb_banister（这是 LayerZero Labs 联合创始人的个人号，只有零散短评和旧图，没有新项目预告。）, @arilitan（这是 LayerZero 前 COO 的个人号，近一年只有 2 条原创闲聊推文，没有项目信息或参与动作。）, @mboilyETH（这是 Bitcoin Ordinals 艺术家的个人号，DMT-CENT 拍卖已经结束，属于已发行的收藏品且并非打新机会。）, @Arietoshi（个人 Ordinals 艺术家号，Ordskul 与 DigiGolds 是已发合集，只有创作更新，无新 mint 或可参与窗口）, @EudemoniaCC（OKX Web3 增长负责人个人号，是交易所员工/KOL，并非可参与的新项目官号）, @Astraluna66（占卜师/内容创作者 KOL，内容为行情感悟与 OKX 活动，非项目官号也无发行）, @liuxiaolin（账号 2 个关注者、仅有 1 条内容为「working」的推文，没有任何项目或发行信息）
- 404/失效 (3): @Santa999, @marygooneratne, @bitcoin2thema
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3797)：ufNext=761, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['台子/Meme']
