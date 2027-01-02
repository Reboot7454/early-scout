# RESULT R3862

- 时间：2027-01-02 19:35 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 142（SmartFollow 17、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 4、五核心栏 KW 6、Mentions 4 + 候选复核 56）
- GetXAPI: balance_total 98.087 -> 97.349 | spendUsdEst≈0.1380
- smartFollow: {"calls": 17, "newHits": 15, "errors": 1}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 894 -> 944 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": false, "GIWA": false, "DogeEVM": false, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=39 nonNft=36 | keywordSentToDs=24 | nonKwSentToDs=4 (probed=57)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=8 | dsFallback=false
- docsSynced: true (candidates=381, bytes=3003001)

## 新收录 (2 张)

- klarheitfi｜Klarheit｜@Klarheitfi｜打新｜focus:false｜links.x=https://x.com/Klarheitfi｜X Layer 上 USDG 收益金库极早期官号，官号自述已上线并预告 KLAR 质押与 Clarity Seats 铸造计划，仍可参与
- sipithard｜SIP (Self-Investing Protocol)｜@SIPithard｜台子/Meme｜focus:false｜links.x=https://x.com/SIPithard｜官号于 2027 年 1 月刚创建，属于极早期；它正在自建 Solana 上的代币发射台，并列出三种发行模式；$SIP 刚上线，仍可参与。

## 观察 / 拒绝

- watch (3): @luciaprotocol（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 营销基础设施极早期官号，官号自述 Season 1 空投进行中、TGE 定于 Q1 2027，仍可参与）, @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: PAWUP 官方账号（pawup.dog），在 X Layer 上的后量子代币发射台，创建于 2026-11，粉丝数极低，仍可自由发起代币，属于极早期发射台项目。）, @OrdDropz（该项目在 Ordinals 上提供发射台和市场，但近期仅有 1 条原创，而且内容还是推广他人拍卖；官号本身没有新的 mint 或发射预告。）
- reject (23): @carsonturner（个人号，内容为生活/体育闲聊，无项目或打新预告）, @david_enim（个人号，内容为AI预测应用与观点分享，非打新项目官号）, @MartinElKhouri（个人号，peaq生态观点分享，无自身项目打新预告）, @RokibahT（个人NFT收藏/创作者号，内容为个人经历与抽奖，非项目官号）, @im_mining（矿业行业媒体，非加密打新项目）, @LayerZero_Labs（LayerZero Labs 官方实体号，已成熟且已发币，非极早期打新）, @caissonone（X Layer 发射台已发币 $ONE 并上线 CoinGecko，属已上线项目，非极早期）, @Mango_protocol（跨链桥/兑换台子，$MANGO 已上线 Memeko 并开放交易，属已上线项目）, @caleb_banister（LayerZero 联合创始人的个人账号，非项目官号，且 LayerZero 生态及 ZRO 已成熟上线，不属于极早期。）, @arilitan（个人账号（前 LayerZero COO，现经营狗保姆业务），不是项目官方账号，也没有可参与的早期打新信息。）, @amiasmg（这是 QED Investors 合伙人的个人 VC 账号，仅讨论 fintech 与 AI，没有官方项目账号信息，也没有可参与的早期打新机会。）, @QEDInvestors（传统 fintech 风险投资机构的官方账号，发布行业研报与播客，不是加密发射或早期资产项目。）, @Bakxys（LayerZero Labs CBO 的个人账号，讨论 ATLAS 等已上线产品，但不是项目官方账号，也没有极早期可参与机会。）, @blakecduncan（Alchemy 开发者个人账号，讨论以太坊升级与 AI agent 账户，没有项目官方发布或打新入口。）, @LoopScale（Loopscale 是已上线运营的 Solana 订单簿借贷协议（3.6 万粉丝、多条金库产品），已不属于极早期新收录范围。）, @HalseyHuth（Moonpay/PayBox 成员个人账号，用来分享行业观察与个人观点，并非项目官方账号，也没有极早期打新内容。）, @PayBox（PayBox 是已成熟上线的 AI Agent 钱包，用户数 57.5 万，已经获得奖项，不属于极早期新收录范围，且属于支付和钱包基础设施。）, @omniriskio（账号发布的是风险科普类内容，最新帖停留在6月，既没有自身的发行或参与预告，也没有发币，属于资讯型账号。）, @LiuGongGlobal（该账号是工程机械制造商的企业号，与加密打新无关。）, @ryanzarick（该账号是 LayerZero 联创的个人号，不属于官方账号，也没有自身的 mint 预告。）, @SteakhouseFi（该账号是已经上线运营的机构级 DeFi 金库和顾问项目，并非极早期项目。）, @reservoir_xyz（该项目的金库产品已经运行数月、TVL 达到数千万，属于成熟在营产品，不是极早期打新项目。）, @soy_synpat（抽样到的 20 条内容全是转推，0 条原创，官号自己没有发布任何发声或预告。）
- 404/失效 (1): @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3863)：ufNext=944, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['GO盘']
