# RESULT R2846

- 时间：2026-12-12 09:31 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 150（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 2、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 48）
- GetXAPI: balance_total 7.092 -> 6.931 | spendUsdEst≈0.1480
- smartFollow: {"calls": 18, "newHits": 1, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 3083 -> 16 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=59 nonNft=53 | keywordSentToDs=22 | nonKwSentToDs=2 (probed=66)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=429, bytes=3084288)

## 新收录 (0 张)

- 无新增收录

## 观察 / 拒绝

- watch (1): @ZeroKnownHQ（Robinhood Chain 代币安全基础设施，账号极早期（47 粉/2026-11 建号）且产品已自助开放，但 $ZKN v2 仅「preparing」，无 mint/白名单等参与入口，先列观察。）
- reject (23): @Hector001X（个人NFT爱好者号，无自有项目或官号预告，仅参与他人白名单）, @X0nderi（个人开发者分析号，无自有项目官号预告）, @crypto_ninjas（新闻媒体号，仅科普解读CAS20标准，按规则不收）, @playcambria（游戏项目且$RSGP已发币上线，老项目不收）, @pandorfsol（个人号，仅参与GIWA测试网活动，无自有项目）, @Dogepay_DRC20（DRC-20代币已上线运行，非极早期新项目）, @tavu_app（隐私聊天App，仅功能更新预告，非打新发行项目）, @brtfit（运动挖矿协议已上线运营，非极早期打新）, @rwaperp（RWA永续合约平台已上线并进入reduce-only，非极早期）, @caleb_banister（LayerZero联合创始人个人号，非项目发行官号）, @arilitan（个人号（前 LayerZero COO），仅转推与闲聊，无任何自有项目预告或可参与入口。）, @amiasmg（QED 合伙人个人号，内容为 fintech/AI 观点，无项目方预告。）, @QEDInvestors（风投机构官号，发研报与播客，非可参与项目。）, @Bakxys（LayerZero CBO 个人号；ATLAS 已正式上线，属已落地成熟项目，非极早期打新。）, @LayerZero_Labs（LayerZero 官方实体号，ZRO 早已发币上线，属老项目基础设施，不在新收录范围。）, @blakecduncan（Alchemy 工程师个人号，讨论后量子签名等议题，无项目预告。）, @LoopScale（Solana 链上信贷协议，产品已上线并有安全事件历史，非极早期可参与标的。）, @HalseyHuth（Moonpay/PayBox 成员个人号，输出 AI Agent 观察，非项目官号。）, @PayBox（AI Agent 钱包产品，iOS/Android 已上线、粉丝 4.5 万，属成熟产品，非打新。）, @flarememecoins（Flare 生态 meme 币链上数据/分析播报号，非极早期可参与的打新项目，无 mint/预售。）, @newonpolsia（Polsia 平台动态播报，罗列用户所做的 SaaS/实体产品（soon 多为非加密产品），无代币/打新。）, @omniriskio（AI 加密风险情报产品，日常行情/鲸鱼行为文案，无代币发售或早期参与入口。）, @ryanzarick（LayerZero 联创/CTO 个人号，发 Zero/ATLAS 技术展望，个人号且无新代币打新。）
- 404/失效 (18): @davis7, @Kaleb, @kaleb0147, @BarmanPalak, @0xcastle_chain, @stagedhappen, @kingprodi, @bladethechamp, @0xSunRun, @AeoriDewa, @influencebyYe, @BreathOfEstova, @marygooneratne, @Facilered, @USDDecentralize, @OndoPerps, @SocketAi, @TrinaVerse
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R2847)：ufNext=16, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['台子/Meme']
