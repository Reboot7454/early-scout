# RESULT R3428

- 时间：2026-12-24 13:58 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 157（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 66）
- GetXAPI: balance_total 115.443 -> 115.44 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 1, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1013 -> 1063 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=71 nonNft=69 | keywordSentToDs=23 | nonKwSentToDs=10 (probed=58)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=3 | dsFallback=false
- docsSynced: true (candidates=392, bytes=2940346)

## 新收录 (3 张)

- officenoun｜another day at the office｜@officenoun｜打新｜focus:false｜links.x=https://x.com/officenoun｜官号自述CC0项目并公布Solana/Tezos免费领取地址，仍可参与，属极早期打新。
- lastlightink｜Last Light｜@lastlightink｜打新｜focus:false｜links.x=https://x.com/lastlightink｜极早期官号（tw=0、fwing=4）有独立官网与Ink链定位，Discord alpha-1捕获，属纯预热官号。
- aipfbtc｜AiPF｜@AiPFBTC｜打新｜focus:false｜links.x=https://x.com/AiPFBTC｜官号极早期(创号2026-12-23/tw=9)，比特币AI PoI铭文协议，firing 1 已开、前100免费可参与，符合极早期+可参与两条。

## 观察 / 拒绝

- watch (1): @martin23_sen（TapeOut 生态交易终端 Firsto 创始人的个人号，BEM 与矿机已上线运行，只发产品升级和宣传内容，没有新的 mint 或开盘可参与。）
- reject (29): @0xZhuya（中文KOL/分析师个人号，内容为行情解读与喊单，非项目官号。）, @rocketinspirit（个人分析师号，内容为Quotrons/Ink生态评论，非项目官号。）, @DennehyNiall（个人创始人号，内容为AI×加密×金融科技评论，非项目官号。）, @nickstarz（个人安全从业者号，内容为AI安全科普，非项目官号。）, @Official_Axil（RWA DeFi金库项目，已上线Binance Wallet并运营活动，非极早期打新。）, @max_romana（个人AI/人工生命视频创作者，明确声明不涉加密，非项目官号。）, @merscovsol（MERS疫情新闻资讯号，与加密打新无关。）, @dogcowCLARUS（$CLARUS已在Solana上线并公布CA与DEX页面，属已发币meme，非极早期打新。）, @votesa（个人KOL/观点号，内容为市场评论、梗图与往事，无自身项目发行或可参与打新动作。）, @maestrobots（成熟Telegram交易机器人产品，多链Maestro One已上线，非极早期新发行。）, @amiasmg（QED Investors合伙投资人个人号，内容为VC与支付评论，无新发行项目。）, @unseendotmoney（已发币($UNSEEN)且产品多次升级上线、有销毁与perp市场，属已上线项目不再极早期。）, @QEDInvestors（老牌风投机构官号，内容为行业研究报告，无打新发行。）, @pocketcoded（仅@ pocketappx 的吉祥物号，只有1条2024年旧推带链接，无发行/参与线索。）, @Bakxys（LayerZero Labs CBO个人号，转发与观点为主，非新项目打新。）, @LayerZero_Labs（知名成熟项目官号，仅公告增持ZRO，非新代币发行或极早期项目。）, @blakecduncan（Alchemy工程师个人号，讨论AI智能体与以太坊升级，无新项目发行线索。）, @LoopScale（Solana 上已上线的借贷协议，主网产品运行且多条产品公告，非极早期、无新发行可参与。）, @HalseyHuth（个人号（Paybox/Moonpay 从业者），非项目官方推特，只有个人观点与转发。）, @PayBox（PayBox 已在 iOS/Android/桌面/网页全端上线，官号4.5万粉且仅转发营销物料，不属极早期可参与项目。）, @kleffew94（个人号（x402 合著者、前 Coinbase/Replit），无项目官方发行或参与入口。）, @caleb_banister（LayerZero Labs 联创个人号，仅发短句/表情，非项目官方发行账号。）, @arilitan（个人号（前 LayerZero COO），近期几乎不原创，无项目发行内容。）, @SOCKETProtocol（2021年起的跨链路由基础设施，产品与生态集成公告为主，已成熟且无新发行可参与。）, @mayan（Mayan 跨链兑换已运行多年、3.5万粉，只有合作与产品迭代，非极早期可参与。）, @TacBuild（TAC 为面向 TON/Telegram 的公链，已主网上线且近期发生跨链桥安全事件，非极早期打新。）, @omniriskio（风险情报内容型账号，推文均为行情/巨鲸评论，无任何发行、白名单或参与入口，且近半年停更。）, @mingren86（这是写 TapeOut、BEM、TapeTape 中文长文的分析型 KOL 号，不是项目官方推特，也没有可参与的早期动作。）, @misaENFP（OKX 品牌经理和个人 KOL 账号，内容为 OKX 产品、X Layer 后量子升级与活动宣传，属大所已上线项目，非极早期可参与新盘。）
- 404/失效 (2): @marygooneratne, @particxle
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3429)：ufNext=1063, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['Elysium']
