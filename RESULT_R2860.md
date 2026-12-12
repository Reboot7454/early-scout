# RESULT R2860

- 时间：2026-12-12 16:31 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 149（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 4.685 -> 4.527 | spendUsdEst≈0.1470
- smartFollow: {"calls": 18, "newHits": 1, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 666 -> 716 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=60 nonNft=51 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=54)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=430, bytes=3021255)

## 新收录 (1 张)

- multipleeyenft｜Multiple Eyes NFT｜@MultipleeyeNFT｜打新｜focus:false｜links.x=https://x.com/MultipleeyeNFT｜官号自己公布并两次确认：12月12日 15:00 UTC 在 OpenSea 给 Robinhood App 铸造 222 枚，单价 0.00104 ETH，属于极早期且仍可参与，符合两条准入要求

## 观察 / 拒绝

- watch (0): 无
- reject (33): @Hector001X（个人NFT收藏互动号，非项目官号，无自有打新预告。）, @morenatiyahh（个人生活/模特账号，无项目或打新信息。）, @yaowenjiaozi_（KOL/社区MOD账号，内容为游戏体验与转推，非项目官号。）, @galenlowkey（个人founder风格账号，仅泛谈perps，无项目官号、链接或可参与入口。）, @openface_ai（开源AI模型归档基础设施，明确无代币无产品，非打新。）, @CalypsoMeme（$CALYPSO已在Solana上线并有DEX交易，非极早期未开盘。）, @IMDK312（交易/KOL账号，发布已上线代币涨幅，非项目官号。）, @ittaia（密码学研究者个人账号，发布科普博客，非打新项目。）, @Graham_008（个人/KOL账号，讨论AI代理与已上线$PAYAI，非项目官号。）, @Mcatxmr（$MCAT已在Stonkfun上线并发币，非极早期未开盘。）, @BreathOfEstova（Monad 上的像素 MMORPG，公开 Alpha 已上线并持续更新版本，属于已运行的游戏老项目，不在收录范围）, @crypto_ninjas（只是研究、资讯类媒体号，主要发布 CAS20、RWA 等新闻解读，没有自己的首发项目，按要求不收）, @playcambria（$RSGP 已于 10 月底上线，可在多家交易所交易；现处 Genesis 预赛季运营阶段，是老项目，不是极早期打新）, @hodlquizapp（比特币答题 App。虽然设有 waitlist（等候名单），但没有代币，也没有 NFT 或铸造计划，属于消费类应用，不是打新或挖矿项目）, @DragonXchain（$DRGX 已 PoW 公平挖矿四年并刚完成减半，属于已成熟的老币，不是极早期项目）, @rwaperp（产品已上线运营，并公告 12/11–12/20 进入 reduce-only 并关闭充值，说明已远离极早期，当前不可参与新开仓）, @CHIBESTJP（个人 KOL 号，主要推广移动挖矿 App，没有项目官号地位，按时不给收录）, @LayerZero_Labs（LayerZero 已发币上线多年，此号只是机构官方号发布持仓公告（已增持 $10m ZRO），并非极早期项目）, @caleb_banister（LayerZero 联创的个人账号。日常闲聊内容，既不是项目官号，也不是极早期标的）, @arilitan（个人号（前LayerZero COO），无项目打新动作）, @amiasmg（QED投资人个人号，非项目官方打新号）, @QEDInvestors（风投机构号，非极早期可参与项目）, @Bakxys（LayerZero CBO个人号，非项目打新号）, @blakecduncan（Alchemy开发者个人号，非项目打新号）, @LoopScale（已成型的链上借贷协议，非极早期可参与打新）, @HalseyHuth（Moonpay/Paybox开发者个人号，非项目打新号）, @PayBox（已成型AI钱包产品，属基础设施非早期打新）, @ZeroKnownHQ（链上代币安全基础设施，产品已自助可用，非打新/预售）, @flarememecoins（Flare生态meme币分析查证号，属媒体工具非项目打新）, @newonpolsia（这是 Polsia 平台用于播报新用户和AI生成小应用的账号，没有发币、mint或预售动作，属于SaaS平台动态，并非加密打新项目。）, @omniriskio（OmniRisk 是已上线的AI加密风险分析工具，时间线全是行情、鲸鱼分析类内容，没有mint、代币首发或仍可参与的极早期动作，属于基础设施而非打新。）, @MaHaDi71Dm（这是个人KOL型免费mint播报号（转发OpenSea、Coinage等项目），并非项目自身官号，属于个人推广号，按规则不收。）, @OndoPerps（Ondo Perps 是已上线的股票和商品永续合约交易产品（app.ondoperps.xyz 可直接交易），属于已发币上线的成熟产品，非极早期可参与打新。）
- 404/失效 (1): @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R2861)：ufNext=716, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['挖矿']
