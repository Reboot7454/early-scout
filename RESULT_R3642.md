# RESULT R3642

- 时间：2026-12-29 03:46 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 142（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 110.911 -> 110.91 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 3, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2362 -> 2412 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=55 nonNft=53 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=42)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=441, bytes=3041363)

## 新收录 (3 张)

- shipliquidity｜Ship Liquidity｜@shipliquidity｜打新｜focus:false｜links.x=https://x.com/shipliquidity｜极早期官号，账号 12-26 新建，仅 2 条推文、4 粉，有自有官网，官号自推 Ink 上的 LP 流动性产品并预告 $SHIP（『On the horizon』）；按官号预告收录门槛即可收录。
- overripenft｜Overripe NFT｜@overripenft｜打新｜focus:false｜links.x=https://x.com/overripenft｜官号自己发布“minting soon”，并开放 WL（白名单）免费 mint 表单（前 500 个免费），属于极早期且仍可参与；没有具体钟点不成为不收录的理由。
- useprooflab｜Proof Labs (PROOF)｜@useprooflab｜打新｜focus:false｜links.x=https://x.com/useprooflab｜Solana 声誉层 PROOF 官号首推，Waitlist 开放、验证钱包赚 XP 可立即参与，符合极早期官号+仍可参与。

## 观察 / 拒绝

- watch (7): @renaissCLTB（已上线 Binance Wallet 的成熟收藏品协议，12-28 仅预告与 @Stoxesfun 的合作新篇章，无 mint 或白名单参与入口，暂列观察。）, @mimcoinbtc（已有上线代币 $MIM 与 Ordinals 藏品的老项目，12-29 仅预告将在 Ink 上发布历史视频与后续 teaser，暂无 mint 或白名单入口，列观察。）, @HookitEcosystem（账号 12-28 新建、仅 1 条推文，极早期，但定位是 @hookitfun 生态的项目与开发者展示聚合号，非项目官号本身，也无自身 mint 或参与入口，列观察。）, @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 该账号是 DogeOS 上由官方背书的可编程代币发射台，处于极早期且 testnet 已全面开放创建和交易代币，仍可参与，符合发射台收录标准。）, @crownbitnft（该账号是极早期的 Ink 链 Free Mint 项目，但官号 0 推文、无官网、无任何自我预告内容，无法确认 mint 信息，只列观察名单。）, @HumanBehindArt（新号 0 推文，仅有官网与「Keep art human」口号，Aden 无预告也无参与入口，先列观察。）, @inkbitsv4（新号 0 推文，仅 bio 自称 Ink 链上收藏品 v4，无官网与参与入口，先列观察。）
- reject (24): @SaiyanCryptoZ（2017 年老号，是个人加密 KOL 的点评号，推文为二手项目观点，无自身发行或打新动作。）, @BagWorkersHQ（个人创作者或艺术家账号，推文以 fan art 与 NFT 抽奖为主，非项目官号，也无新发行或参与入口。）, @Aki_DesRois（AI 动漫混剪剧集创作者，内容为动画预告与发布，与加密打新完全无关。）, @Big_Wealthz（个人推广或抽奖号，推文是免费试用与邀请链接薅羊毛内容，还夹带不适合收录的内容，非项目官号。）, @Odogwu（个人 KOL 或版主号，推文为对 NOAH 研究工具的软性推广与闲聊，非项目官号，也无打新参与入口。）, @0xLamps（个人创始人账号，推文为 AI 与社交平台观点闲聊，无项目发行、mint 或参与入口。）, @Oringold_（该账号是个人 KOL/自媒体，只做 CAS20 标准科普与叙事解读，不是项目官号，也没有任何仍可参与的早期额度。）, @CyreneAI（这是已在 Solana 上运营的代币化融资平台，每周都有项目上线，既不是极早期项目，也没有新的早期参与份额。）, @amiasmg（该账号是 QED Investors 合伙人的个人账号，只讨论 fintech 投资观点，没有项目发行或早期参与机会。）, @ethnimbus（这是以太坊共识客户端的开发团队，属于协议基础设施，不属于打新或早期发行标的。）, @QEDInvestors（这是全球 fintech 风投机构的官号，内容为投资报告与行业观点，没有可参加的早期发行。）, @Wrinkle_fun（这是 Ink 链上的小游戏项目，$WRINKLE 代币与 888 个 NFT 的 mint 都已经上线，不再处于极早期可参与窗口，而且游戏类项目不属于本次收录范围。）, @Bakxys（该账号是 LayerZero Labs CBO 的个人账号，内容为项目宣传与观点，并非新项目官号，也没有可参与的早期额度。）, @KosovoWem（科索沃能源与矿业女性行业协会，非加密项目，与打新无关。）, @LayerZero_Labs（LayerZero Labs 主体号，ZRO 早已发币，仅财库增持公告，非极早期可参与项目。）, @blakecduncan（个人号（Alchemy 工程师），非项目官方推特。）, @LoopScale（已上线成熟 Solana 借贷协议，有金库与保险库产品，非极早期打新。）, @HalseyHuth（个人号（Paybox 建设者/KOL），非项目官方推特。）, @PayBox（产品已在 iOS/Android/桌面全平台上线，属成熟产品，无预热或候补发行入口。）, @kleffew94（个人号（x402 联合作者/KOL），非项目官方推特。）, @HODLonAnubis（$HODL 已通过 OFTFUN 发币上线并登上 CoinGecko，属于已发币项目，不符合「极早期、仍可参与」要求）, @AstraCoreGlobal（Anubis 生态钱包/DEX 基础设施产品，已上线运营；推文只是帮 Call Dog 做白名单导流，并非自身极早期发行）, @Anubis_Labs（AnubisChain 生态孵化器与资金机构，内容为增长方法论、节假日与辟谣声明，无早期可参与发行）, @caleb_banister（LayerZero Labs 联合创始人个人号，非项目官方账号，且无任何打新或参与窗口）
- 404/失效 (2): @https, @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3643)：ufNext=2412, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['GO盘']
