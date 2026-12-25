# RESULT R3506

- 时间：2026-12-26 07:45 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 140（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 114.213 -> 114.213 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1796 -> 1846 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=47 nonNft=45 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=40)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=416, bytes=2991198)

## 新收录 (2 张)

- heddleonchain｜Heddle｜@Heddleonchain｜台子/Meme｜focus:false｜links.x=https://x.com/Heddleonchain｜极早期发射台官号（12-25新建、仅2推），宣布Token soon且机制公开、无CA，仍可参与
- infinity-memes｜Infinity Memes｜@Infinity__Memes｜台子/Meme｜focus:false｜links.x=https://x.com/Infinity__Memes｜极早期官方号（12-26新建、5推），INFINITY代币刚上线并公布CA，发射台机制公开，仍可参与

## 观察 / 拒绝

- watch (4): @Merynlo（个人白名单刷号，密集参与 @BlockBondETH 免费 mint(1/1)、@plumpshq、Circ 等第三方项目，均为被第三方提及而非官号自述，按规则只可列 watch 不建卡。）, @wslhca（个人白名单刷号，转发 BLOCKBOND 免费 mint 与 ink20 邀请码，均为第三方项目提及，按规则列 watch 不建卡。）, @kerlve（个人内容创作者，转发 @itia 创世发售细节（12 月 29 日 13:00 UTC、OpenSea、Ethereum、1111 供应），但非项目官号，按规则只可列 watch，且非官号确认不作 ≤2h 开盘通知。）, @Zibitechfun（官号12-24新建的Solana后量子安全项目，代币已上线两天，属安全基础设施，暂列观察）
- reject (28): @Gathi32（个人 NFT 收藏号（Normies 收藏家），推文为收藏、gift、抽奖与年度持仓盘点，无自有项目官号预告，属个人号不收。）, @Joseadeoye（个人账号，内容为日常吐槽与情绪帖，仅一次转发他人 agent mint 链接，非项目官方推特。）, @yugenioo（个人 KOL/数据号，发布 NFT 估值观点与自建 smart-account 雷达统计，无自有项目或官号预告。）, @Mahoragapolymat（个人开发者号，21 条中转推 20 条，唯一原创为 OpenSea 手机端体验推广，无项目官号预告。）, @FINZY_X（个人 KOL/主播号（@moovexyz、@Oncoin_Live），内容为支付换汇推广与八卦，非极早期项目官号。）, @0xAvii1（个人社区管理员号（@SeizeCTRL、@ovolsnft 等），发持仓与 meme 吐槽，无自有官号预告。）, @dilgsy（个人 NFT 收藏号（Ape #7689），讨论购入 Chimpers/Azuki/Moonbirds 等老项目，无自有发行或早期 mint。）, @CanaryFunds（老牌加密ETF发行商（LTC/SOL/INJ/HBAR ETF），已成熟运营，非极早期打新项目）, @amiasmg（QED投资人的个人号，只发AI与金融科技观点，与LayerZero无关，非项目官号）, @TheCryptoPills（2021年发行的老牌NFT系列（Micha Klein），已铸造完毕，只做旧作宣传与样品展示）, @xiaozhanyangx（个人开发者/KOL号（TapeOut生态自研工具），非项目官方账号，仅预告自研产品）, @deadpouule（创始人个人号，Hookit发射台已上线运行并有代币交易，属已上线项目而非新开盘）, @QEDInvestors（老牌金融科技VC机构号，与LayerZero无关，无任何早期打新标的）, @hashdex（巴西老牌加密ETF与指数机构（HASH11等），成熟金融产品，非极早期项目）, @Megalodon9491（Canton 生态个人 KOL，带邀请码推广 supanova 发射台新币，非项目官号，不收。）, @Bakxys（LayerZero CBO 个人账号，非项目官号，且 LayerZero 早已成熟上线发币。）, @Rafacampos271（比特币 $DOG 社区粉丝个人号，自制同人小游戏，非项目官号且项目早已上线。）, @LayerZero_Labs（LayerZero Labs 实体官方号，但仅发布回购 ZRO 财库声明，项目成熟已发币。）, @DiscoveryAlert（澳洲 ASX 矿业股票资讯工具账号，与加密打新无关，无代币或预售。）, @blakecduncan（Alchemy 工程师个人号，非项目官号，无任何发行或参与线索。）, @clanker_world（成熟 Base 发射台官号（2024 年上线、5.7 万推文），非极早期新盘且无早鸟窗口。）, @LoopScale（Solana 借贷协议已上线运营多年，非极早期项目，无新代币发行。）, @HalseyHuth（个人号（PayBox 成员），非项目官号，内容为 AI 与 x402 观点讨论。）, @PayBox（AI 代理钱包产品已在 iOS/Android/Web 上线（4.5 万粉），无代币发行或预售窗口。）, @kleffew94（个人号（x402 合著者、天使投资人），内容为观点推文与转发，无自建项目官方预告或可参与的极早期入口。）, @caleb_banister（LayerZero Labs 联合创始人个人号，推文稀疏且无新项目预告，LayerZero 早已发币上线，非极早期。）, @arilitan（前 LayerZero COO 个人号，原创极少（2 条），无任何项目官号预告或可参与入口。）, @AnubisLayer1（Anubis Chain 已于今年 4 月主网上线，自述 2.8 亿笔交易、200 万账户，属已上线运行的老项目，非极早期。）
- 404/失效 (1): @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3507)：ufNext=1846, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['台子/Meme']
