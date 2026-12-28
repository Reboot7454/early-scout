# RESULT R3646

- 时间：2026-12-29 05:46 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 142（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 110.788 -> 110.788 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 2, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2562 -> 2612 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=56 nonNft=53 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=42)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=443, bytes=3045276)

## 新收录 (1 张)

- clawcordx｜ClawCord｜@ClawCordX｜打新｜focus:false｜links.x=https://x.com/ClawCordX｜官号明确宣布 $Clawcord 即将在 XLayer 的 flap.sh 发射，仍可参与，符合极早期官号预告收录。

## 观察 / 拒绝

- watch (7): @mimcoinbtc（$MIM 已发币的既有项目官号，只预告 Ink 新章节 teaser，没有可参与入口。）, @renaissCLTB（项目已上线且规模较大，仅说与 @Stoxesfun 新章节细节将至，暂不构成极早期可参与入口。）, @FuelTheFireRH（极早期账号(0推文)仅bio写Free Mint，无官号预告内容，暂列观察）, @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: DogeOS生态极早期发射台，官号持续发布testnet开放与代币创建预告，仍可参与）, @HumanBehindArt（2026-12-23 新建、官网已开，但官号 0 推文、无任何 mint/预告，只有第三方提到也不够；先列入 watch。）, @inkbitsv4（2026-12-27 新建、Ink 链上藏品项目，但官号0推文无任何 mint 预告，先列 watch。）, @AstraCoreGlobal（钱包+DEX 产品本身无自有 mint/预售，可参与的是第三方 @Call_Dog_ $OFT 白名单经其钱包通道，非本项目开盘。）
- reject (26): @Lyxxprime（个人 Solana 抽奖互动号，既非项目官号，也没有任何打新或预售线索。）, @hdextracts1（个人加密货币 KOL 杂谈号，没有项目官号身份，也没有打新活动。）, @Aki_DesRois（AI 动漫短片个人创作者，与加密打新无关。）, @Big_Wealthz（个人 KOL 和推广号，内容为免费试用与返佣链接，不是项目官号。）, @Odogwu（个人 KOL 为第三方研究工具 NOAH Scout 做推广，不是发行性或早期参与项目。）, @lilbro（个人散户评论号，在第三方平台上闲聊，自身没有项目或发行。）, @RamzRiyadh（链上研究 KOL 长文线程，讨论 Base、x402、vAPI 生态，不是项目官号。）, @Sumitboy_007（个人开发者高频喊单自己已上线的 $COURT 代币，且已发币上线，不符合极早期仍可参与。）, @leftclickbuynft（老牌NFT艺术家/创始人个人号，非新项目官号，无打新预告）, @Oringold_（中文MEME叙事KOL，仅解读CAS20标准，非项目官号）, @amiasmg（QED投资人个人号，非项目官号）, @CanaryFunds（ETF发行商机构号，已上线产品，非极早期打新）, @QEDInvestors（风投机构号，非项目官号）, @Wrinkle_fun（链上游戏项目，已发币上线，游戏类不收）, @MeteoraEco（成熟生态官号，非极早期项目）, @Bakxys（LayerZero高管个人号，非项目官号）, @hashdex（2018年成立的ETF资管机构，已发产品(NCIQ/HASH11)，属成熟老项目而非极早期打新。）, @LayerZero_Labs（LayerZero 主项目本体，$ZRO 早已发行上线，属已发币老项目，不在极早期收录范围。）, @blakecduncan（个人号，Alchemy 工程师，不是项目官方账号。）, @LoopScale（Solana 上成熟借贷/金库协议，已上线多链产品与收益策略，非极早期打新项目。）, @HalseyHuth（个人号（Moonpay/Paybox 从业者），非项目官方账号。）, @PayBox（AI agent 钱包已上线 iOS/Android/桌面，属成熟产品，本轮无 mint/发射预告。）, @kleffew94（个人号（x402 联合作者、前 Coinbase），非项目官号。）, @HODLonAnubis（项目代币 $HODL 已在 OFTFUN 上线并登陆 CoinGecko，属于已发币上线 meme，非极早期、无新增参与入口。）, @Anubis_Labs（定位为 AnubisChain 生态孵化器与资本引擎，推文全为运营方法论、节日问候与辟谣声明，无任何 mint/预售或可参与入口。）, @caleb_banister（LayerZero Labs 联合创始人个人账号，非项目官号，且近期推文均为短句互动与旧梗。）
- 404/失效 (2): @https, @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3647)：ufNext=2612, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['台子/Meme']
