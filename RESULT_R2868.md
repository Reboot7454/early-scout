# RESULT R2868

- 时间：2026-12-12 20:31 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 152（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 64）
- GetXAPI: balance_total 43.316 -> 43.154 | spendUsdEst≈0.1500
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1066 -> 1116 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=87 nonNft=78 | keywordSentToDs=22 | nonKwSentToDs=10 (probed=59)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=2 | dsFallback=false
- docsSynced: true (candidates=435, bytes=3011246)

## 新收录 (2 张)

- quorumkin｜QUORUMKIN｜@quorumkin｜打新｜focus:false｜links.x=https://x.com/quorumkin｜BNB链极早期链上agent NFT，免费mint进行中仍可参与
- stockfomo｜StockFOMO｜@StockFOMO_｜打新｜focus:false｜links.x=https://x.com/StockFOMO_｜BNB链极早期代币化股票篮子项目，官号预告fair launch coming soon

## 观察 / 拒绝

- watch (1): @galenlowkey（极早期个人builder阐述链上高杠杆perp产品愿景，但无明确项目官号、官网或开盘信息，暂观察。）
- reject (29): @morenatiyahh（个人模特/艺术家生活号，无任何加密项目或打新预告。）, @yaowenjiaozi_（KOL/社区mod号，内容为游戏体验与NFT转售心得，非项目官号。）, @IMDK312（交易员喊单KOL，发布各meme币涨幅截图，非项目官号。）, @ittaia（分布式计算研究者个人号，内容为密码学教学，非项目。）, @Graham_008（个人号围绕$PAYAI(PAYAI Network)喊单，非项目官号。）, @Mcatxmr（已发币上线(Launched on Stonkfun)且有CA，属已上线项目。）, @Qepe_OnSol（已发币并有CA在DEX交易，属已上线meme，不可再早期参与。）, @dcVires（已发币$CSD的宣传号，属已上线代币，非未开盘极早期。）, @0x50484244（AI硬件/模型(Astra)技术个人号，内容为PCB与模型能力，非加密打新项目。）, @Icebergdotcash（已上线运营的prop firm，有代币和回购，非极早期打新）, @TekiiiMP（KOL/撸毛个人号，非项目官号）, @BreathOfEstova（已上线MMORPG游戏，非打新）, @crypto_ninjas（新闻资讯媒体号，非项目方）, @playcambria（已上线MMO游戏，代币已发）, @Dogepay_DRC20（已发币DRC-20老项目，非极早期）, @rwaperp（已上线perp平台且进入reduce-only模式，非极早期）, @lakzonevn（NFT mint日历聚合号，非项目方官号）, @Payward（Kraken 母公司，自 2013 年起运营的成熟金融集团，不属于极早期项目，也没有 mint 或白名单参与入口。）, @LayerZero_Labs（ZRO 已发币的老项目官方实体账号，非极早期，无新 mint 或白名单预告。）, @caleb_banister（LayerZero 联创的个人号，以闲聊和转推为主，非项目官号，无发行预告。）, @arilitan（LayerZero 前 COO 的个人号，几乎全是转推，非项目官号，也无任何发行预告。）, @amiasmg（QED Investors 合伙人的个人号，属于风投人士，不是项目方官号，也没有发行或白名单预告。）, @qivaliseu（该项目是欧洲银行联盟的欧元稳定币（EMT），属于受监管基础设施；白皮书已经发布，宣称 2027 年才开放公众，目前没有 mint 或白名单入口。）, @QEDInvestors（这是全球 fintech 风投机构的官号，发布行业研究，不是项目发行方，没有打新信息。）, @Bakxys（LayerZero CBO 的个人号，讨论已上线的 ATLAS 等既有产品，不是新项目官号，也没有 mint 预告。）, @blakecduncan（Alchemy 工程师的个人号，主要讨论抗量子签名与行业政策，非项目官号，无发行预告。）, @LoopScale（这是 Solana 上已经上线的订单簿借贷协议，产品成熟且已有代币和审计事件，非极早期，没有 mint 或白名单。）, @HalseyHuth（个人号，Moonpay/Paybox 员工，非项目官号，无打新预告）, @PayBox（已上线产品（iOS/Android/Web 可用），非极早期打新，无 mint 预告）
- 404/失效 (2): @TheVIPER0224, @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R2869)：ufNext=1116, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['Elysium']
