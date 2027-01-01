# RESULT R3832

- 时间：2027-01-02 04:31 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 145（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 104.817 -> 104.804 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 1, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2511 -> 2561 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=47 nonNft=42 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=45)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=381, bytes=2996647)

## 新收录 (0 张)

- 无新增收录

## 观察 / 拒绝

- watch (4): @ClawrenceOnInk（新号（今日创建）发的是已上线Meme $CLAWRENCE 及烧 $MNTA 机制，CA已公开属已发币，暂不建卡但值得盯后续玩法。）, @yvngxruddy2_0（自述在build @tesserafi 但官号只发观点长文，无mint/白名单/开放信息，暂不建卡。）, @luciaprotocol（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 这是项目官方账号，AI 代理营销协议仍在 closed beta，可加入，Pre-TGE 空投 Season 1 进行中，符合“官方账号、极早期、仍可参与”。）, @caissonone（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 这是 X Layer 上的极早期代币发射台官方账号，基于 Uniswap v4；上线仅 4 天，任何创作者仍可零费用发币并永久锁仓，仍可参与，按发射台规则收录。）
- reject (30): @CallOfTheStarsX（#NakedArmy 旗下成熟NFT系列（已近一年、推文数千），当前仅办艺术征集与新年抽奖，官号无新mint/预售预告。）, @WeirdW3Nerd（个人KOL/设计品牌号，内容为合作项目与NFT GTD抽奖转发，无可参与的自有发行。）, @Mcpee_xr（个人号（音乐/日常），6.4万推文、无加密项目发行或参与入口。）, @MiaXonX（交易类KOL，提及 Pumpfun/「Elysium」仅为转述他人产品，非项目官方发布。）, @DwellWeb3（行情/宏观分析号，内容为 $BTC/$ZEC/$WLFI 观点，无项目发行或可参与动作。）, @0x_Rafnal（内容创作者个人号，仅泛推 @bulktrade 积分空投，属第三方提及且账号本身非项目官号。）, @Ravondir（Research/资讯类KOL，内容为 TxFlow/Fluton 等第三方积分与行业新闻，非项目官号。）, @P_hexx（动效/营销设计师个人号，仅转发与一条给 @clipur 做素材的帖子，无项目发行。）, @Treggs6（这是 Seedplex 相关人员的个人号，不是项目官方账号，内容都是个人观点和转发，因此不收录。）, @DogiDrc20（这是 2023 年 3 月已在 Dogecoin 上公平铸造的 DRC20 老项目，不属于极早期，也没有可参与的打新入口。）, @KaspaAce（这是 Kaspa 矿工和爱好者的个人账号，只分享 PoW 观点与视频，不是项目官方。）, @amiasmg（这是 QED Investors 合伙人个人账号，发布的是 fintech 和支付评论，不是项目官方账号。）, @kaleidoswap（这是官方账号，但产品已在主网上线（Browser Extension 1.0），属于老项目和基础设施类，不是极早期打新项目。）, @QEDInvestors（这是 VC 机构账号，发布 fintech 行业研究报告，不是可参与的打新项目。）, @LiquidiumFi（这是已上线运营的 BTC 与 ETH、ICP 跨链借贷平台，年内借贷 583 万美元，属于老项目且并非打新。）, @Bakxys（这是 LayerZero Labs CBO 的个人账号，内容为公司公告转发与个人观点，不是新项目官方账号。）, @sonsofsatoshi0（项目 2024 年即上线且近半年官号无更新，无新 mint 或预售可参与，不是极早期。）, @LayerZero_Labs（LayerZero 官方成熟实体，仅发 ZRO 二级增持公告，无打新机会。）, @blakecduncan（个人号（Alchemy 工程师），仅技术讨论，无项目发射信息。）, @LoopScale（Solana 借贷协议已上线运营，无新 mint 或可参与的新发射。）, @HalseyHuth（个人号（PayBox/MoonPay 成员），非项目官号，无发射预告。）, @PayBox（AI Agent 钱包已在 iOS/安卓/桌面正式上线并大规模运行，非极早期。）, @kleffew94（个人号，仅 AI/agent 观点，无项目发射与参与入口。）, @caleb_banister（LayerZero 联合创始人个人号，仅闲聊帖，非项目打新官号。）, @arilitan（前 LayerZero COO 的个人号，无任何可参与的发射动作。）, @omniriskio（AI 风控分析类产品官号，内容为行情科普，无 mint/预售可参与。）, @iruletrenches（48K粉交易员个人号，仅评论交易/OKX与X Layer，无所属项目官号与新盘，不符合新收录两条。）, @mboilyETH（比特币生成艺术家个人号，DMT-CENT #1/#2 竞拍已结束上线，非极早期可参与新盘。）, @Arietoshi（Ordinals 艺术家个人号，Ordskul/DigiGolds 为既有作品与长期建设更新，非尚未开盘的极早期项目。）, @ryanzarick（LayerZero 联合创始人兼CTO个人号，LayerZero/ATLAS/Zero 均已上线，非早期新项目。）
- 404/失效 (2): @https, @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3833)：ufNext=2561, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['GO盘']
