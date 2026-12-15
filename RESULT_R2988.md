# RESULT R2988

- 时间：2026-12-15 08:55 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 148（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 5、Mentions 2 + 候选复核 66）
- GetXAPI: balance_total 21.227 -> 21.026 | spendUsdEst≈0.1460
- smartFollow: {"calls": 18, "newHits": 3, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 832 -> 882 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": false, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=74 nonNft=66 | keywordSentToDs=23 | nonKwSentToDs=10 (probed=59)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=3 | dsFallback=false
- docsSynced: true (candidates=371, bytes=2813618)

## 新收录 (1 张)

- runeth-token｜RUNETH｜@Runeth_token｜打新｜focus:false｜links.x=https://x.com/Runeth_token｜极早期官号（tw=12、fwing=2）已发布完整发射流程与挖矿机制，仍可参与，符合极早期官号预告收录。

## 观察 / 拒绝

- watch (3): @MakerMindSol（Solana上已发币MIND并运行中的交易机器人群体，属已上线项目而非极早期打新。）, @copylefted_eth（Ethereum上神经网路mint项目（neuralady）正在铸造中，但已进入mint阶段且非明确打新窗口，列观察。）, @claylabsinc（极早期官号（tw=13、fwing=5）发布多条视频预热，但内容为游戏/网页创作工具，属游戏类，按规则游戏不收，列观察。）
- reject (29): @leaps_finance（已上线Solana dApp Store的期权收益产品，属成熟DeFi项目，非极早期打新。）, @realfi_co（已发币USDrf并运行中的RWA稳定币项目，市值数百万美元，属成熟项目。）, @Oliver6768（个人号（ConvergeAI CEO），非项目官方号，且为AI产品非加密打新。）, @0xhimark（个人号，内容为milady图片与闲聊，非项目官方号。）, @josefchen（个人号（投资人），内容为投资观点与转推，非项目官方号。）, @FramaTrading（老项目（2020年创建），内容为招聘与研究合作，非极早期打新。）, @TollyLabs（已上线运营的RGB比特币发射台，非极早期新项目）, @LayerZero_Labs（LayerZero官方实体号，非打新项目）, @bitflow（Stacks上成熟DEX，已运营多年）, @Poqum_wallet（已上线主网的钱包产品，非打新/发射台）, @crypto_ninjas（新闻媒体号，非项目官号）, @QasedNetwork（$QSD已上线交易，非极早期未开盘项目）, @caleb_banister（LayerZero联合创始人个人号，非项目官号）, @GraniteBTC（已运营多年的比特币借贷协议，非极早期）, @Stillslats（已上线Base的成熟借贷产品，非极早期）, @arilitan（LayerZero前高管个人号，非项目官号）, @pantheonvaults（平台已成熟运营，90+ 创作者指数金库与代币均已上线交易，不是极早期仍可参与的新盘。）, @amiasmg（QED 投资人的个人号，内容为行业观点与转发，非项目官号也无发行动作。）, @useautonomo（AI API 发射台，$AUTONOMO 已发币并上线运行、开发日志活跃，非极早期可参与新盘。）, @QEDInvestors（老牌 fintech 风投机构号，只发行业报告与播客，无项目代币发行。）, @VelarBTC（2023 年上线的比特币 DeFi 旧项目，PerpDEX 已遭资金被盗事件，无新发行。）, @schiffygld（Robinhood 链上游戏化 Meme 已发币并有 3000+ 持有数据，游戏向且非未开盘新盘。）, @Bakxys（LayerZero Labs CBO 的个人号，只发观点与合作转发，不是项目发行官号。）, @one_bns（Stacks 上老牌比特币域名身份项目，产品早已运行且无新代币发行。）, @blakecduncan（Alchemy 工程师的个人号，讨论后量子签名与政策，无项目发行线索。）, @ArkadikoFinance（2021 年上线的 Stacks 稳定币协议，只有既有金库运维内容，无新发行。）, @LoopScale（已上线运营的借贷协议，非极早期打新项目）, @HalseyHuth（个人号，非项目官方账号）, @PayBox（已上线产品（钱包/卡片），非极早期打新项目）
- 404/失效 (1): @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R2989)：ufNext=882, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['Elysium']
