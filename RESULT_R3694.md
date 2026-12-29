# RESULT R3694

- 时间：2026-12-30 07:16 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 141（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 109.504 -> 109.503 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1845 -> 1895 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=53 nonNft=50 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=41)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=446, bytes=3058016)

## 新收录 (1 张)

- crwnfun｜Crwn.Fun｜@CrwnFun｜台子/Meme｜focus:false｜links.x=https://x.com/CrwnFun｜Base生态极早期发射台官号（仅10粉、简介明确token launchpad），无推特钟点不构成不收录理由，按发射台收录。

## 观察 / 拒绝

- watch (2): @luciaprotocol（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 项目官号，Pre-TGE空投活动进行中、闭测可参与、TGE定Q1 2027，属仍未发币的极早期打新标的。）, @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: DogeOS上极早期发射台官号（66粉、测试网已开放可创建交易代币），按发射台收录。）
- reject (31): @Ox_pms（个人NFT/加密参与型账号，自己无官网和项目，只参与他人mint面试与抽奖，不算项目官号。）, @bsentrylauncher（官号12-30宣布已在Ink上线且空投已完成，属已发币上线项目，按规则不收。）, @Nishat20907456（个人KOL抽奖号，只为他人项目做GTD/WL抽奖，非项目官方账号。）, @JosephineOriak_（个人memecoin交易/写作账号，只评论他人项目NFT，无自有项目与发射预告。）, @cRs727（个人NFT艺术家账号，只展示1337Skulls二创，无项目官网和开盘/铸造预告。）, @CrackedDev（个人dev账号推广已发行并有合约地址的$inkulecat（Ink链meme），属已发币上线，不收。）, @jessexai_（AI/科技新闻观点号，非加密项目官方账号，无任何打新或铸造预告。）, @GeoApo13（个人KOL账号，只推@peaq叙事，不是项目官方账号，也无自身发射预告。）, @CryptoSupport7（Web3营销、募资与上所代理服务号，非项目官方，也与打新无关。）, @_joeharris（个人生活账号，无加密内容，也无项目或打新信息。）, @Treggs6（个人创始人/KOL号，主谈Launch to Seed代币理念，非项目官方打新事件，按个人号不收。）, @UmbraPrivacy（成熟隐私协议官方号（3.6万粉、产品已上线），无预售/mint打新事件，非极早期。）, @amiasmg（QED投资人个人账号，非项目官号，无打新事件，按个人VC号不收。）, @OnChainGm（已成熟的每日任务/水龙头聚合工具（2.8万粉），非打新项目，无预售/mint，属基础设施。）, @QEDInvestors（风险投资机构官号，非打新项目，无预售/mint事件，按投资机构不收。）, @MeteoraEco（Meteora成熟生态大号（1.8万粉、已上线多年），非极早期，仅为生态营销内容，无打新事件。）, @Bakxys（LayerZero CBO个人账号，非项目官号，属个人号不收（LayerZero已发币非新打新）。）, @SlateAgent（官号已宣布 $SLATE 经 Montra 在 Elysium 免费上线并开放交易，属已发币上线；产品为 AI 协作工具，非极早期可参与窗口。）, @LayerZero_Labs（LayerZero 官方主体号，ZRO 早已上线，仅 11-07 发布自购 1000 万美元 ZRO 的财务公告，非极早期机会。）, @0xOBSlDlAN（个人创始人号，内容为宏观与加密新闻日报式复盘及股票话题，未见可参与的新发行或预告。）, @BoomBotsOnSui（Sui 上坦克对战游戏，$BOOM 已流通、NFT 铸造与创作者市场均已运营上线，属已上线游戏不在收录范围。）, @blakecduncan（Alchemy 工程师个人号，讨论以太坊与智能账户技术观点，非项目官号也无任何发行预告。）, @LoopScale（Solana 借贷协议官方号，多个金库产品（SMB Leverage、DAWN 等）已在运营，属成熟 DeFi，无新发行窗口。）, @HalseyHuth（个人 KOL 号，内容为 x402/AI 代理观点与转发他人项目，无自身项目发行或可参与预告。）, @PayBox（AI Agent 钱包产品已在 iOS/Android/桌面/Web 上线，官号仅宣传短视频与转推，无新代币或预售预告，非极早期。）, @kleffew94（个人号（x402 作者之一、前 Coinbase/Replit），仅技术观点与转发，无项目发行或可参与预告。）, @caleb_banister（LayerZero 联合创始人个人号，推文为闲聊表情与转发，无任何新项目或发行预告。）, @arilitan（个人账号（前LayerZero COO），非项目官号，无任何打新或早期参与信息。）, @omniriskio（AI加密风险分析工具，属基础设施/数据产品，无代币发行或早期参与入口。）, @ZeroScanNet（LayerZero Zero链社区区块浏览器（基础设施），非新项目发行，无参与入口。）, @dogdamassa（2022年已上线的老Meme项目，非极早期，无新mint或参与窗口。）
- 404/失效 (1): @marygooneratne
- 软债探测：{"canton": "err", "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3695)：ufNext=1895, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['打新']
