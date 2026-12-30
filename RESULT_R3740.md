# RESULT R3740

- 时间：2026-12-31 06:30 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 142（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 108.831 -> 108.827 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 1, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1028 -> 1078 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=53 nonNft=49 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=42)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=420, bytes=3027525)

## 新收录 (1 张)

- ask-gtp｜Global Trust Protocol (GTP)｜@ask_gtp｜打新｜focus:false｜links.x=https://x.com/ask_gtp｜极早期官号首发项目介绍（11月建号、fwing=1），官网独立且首推高浏览，符合新收录两条要求

## 观察 / 拒绝

- watch (6): @caissonone（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 这是 X Layer 上的极早期代币发射台官方号（粉丝 502、推文 20、11 月底新建），平台仍可参与。）, @HumanBehindArt（官号 0 推文，仅创始人账号提到申请暂停，信息不足，列入观察。）, @luciaprotocol（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 营销基础设施项目官方号，PRE TGE 空投与闭测仍在进行，属极早期且可参与。）, @syntral_（极早期AI Agent目录官方号，活跃但暂无代币/mint/白名单等打新元素，先观察。）, @DannyHongBlog（创始人个人号，项目官号 @HumanBehindArt 仍 0 推文未发声，申请通道暂停，仅列 watch 不建卡。）, @GIWA_by_Upbit（命中基础设施/Marketplace 规则兜底转 watch | DS原判: Upbit 旗下 GIWA 链官号，主网未上线、仅测试网运行，仍处极早期且可参与，按新门槛收录。）
- reject (27): @albertbogoraz（个人号，内容为 Robinhood NFT 转发抽奖与交易吐槽，非项目官号）, @123_capital（做市商机构号，仅发订单簿研究数据，无代币发行或打新动作）, @Bullishboyx（个人 KOL 号，内容为替他人 NFT 项目做抽奖与白名单分发）, @farmingdotfun（游戏类项目（farming MMO），按规则游戏不收，且官号自述无代币/无空投）, @airdropfamer_（个人内容创作者/KOL，发币安与 Bittensor 生态点评，非项目官号）, @TheBlackZedef（个人 NFT 收藏/创作号，内容为二创与 meme 投稿，非项目官方）, @Theendin_（个人 KOL 号，内容为他人推广抽奖与他项目风险点评）, @prophubpro（预测市场 Prop Firm 服务号，已运营并做大额赠金，非极早期发行/发射台）, @ncsgy（Ethereum 基金会个人研究者账号，非项目官方推特）, @Treggs6（这是个人号，不是项目官方账号；内容是对 Launch to Seed 和 Seedplex 的个人评论。）, @CHIBESTJP（这是 KOL 与媒体推广号，推广多个手机挖矿项目，不是项目官方账号。）, @amiasmg（这是 QED 投资人的个人号，不是项目官方账号。）, @QEDInvestors（这是全球风投机构的官方账号，不是打新项目。）, @Bakxys（这是 LayerZero CBO 的个人号，不是项目官方号；相关项目已上线。）, @LayerZero_Labs（这是 LayerZero Labs 官方号，但 ZRO 已发币上线，属老项目，不符极早期。）, @blakecduncan（这是 Alchemy 员工的个人号，不是项目官方账号。）, @LoopScale（老牌链上借贷协议，SMB金库等产品已上线运行，非极早期打新项目。）, @HalseyHuth（个人号（@Moonpay/@Paybox 开发者），非项目官方号。）, @PayBox（AI Agent钱包产品已在iOS/安卓/桌面/Web上线，非极早期打新。）, @newgodev（个人Web3安全研究员，开源工具分享，非项目官方号。）, @kleffew94（个人号（ex-Coinbase AI GTM），仅观点分享，非项目官方。）, @caleb_banister（LayerZero联合创始人个人号，非早期打新项目。）, @arilitan（个人号（前LayerZero COO/前The Athletic CPO），非项目官方。）, @zksecurityXYZ（加密安全审计公司服务号，属基础设施/服务，非打新项目。）, @0xTugg（个人号，正搭建@pairdotfund，仅为个人动态分享。）, @omniriskio（AI 风控情报内容号，无代币、无发行或参与入口，属资讯/工具类，不收。）, @ZeroScanNet（Zero 链区块浏览器工具号，纯数据播报，无 mint/空投或参与动作，基础设施不收。）
- 404/失效 (3): @marygooneratne, @TokyoAfterglow_, @DivoraAgent
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3741)：ufNext=1078, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['挖矿']
