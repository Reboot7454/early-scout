# RESULT R3706

- 时间：2026-12-30 13:16 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 141（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 18、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 109.348 -> 109.342 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 2, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2445 -> 2495 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=50 nonNft=47 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=42)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=452, bytes=3066403)

## 新收录 (1 张)

- trysiege｜SIEGE｜@trysiege｜台子/Meme｜focus:false｜links.x=https://x.com/trysiege｜极早期官号(tw=6,fwing=0)，官号明确发Coming soon预告，Solana meme游戏化代币仍可参与

## 观察 / 拒绝

- watch (4): @luciaprotocol（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 项目官号；$LCI 未 TGE（2027 Q1），Season 1 空投和封闭测试仍可参与，符合极早期、仍可参与两条收录门槛。）, @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: DogeOS 生态官号；测试网全面开放，可立即发币与交易，属于极早期且仍可参与（类别：DogeEVM）。）, @Elyon_Chain（官号空投任务仍开放，但已有 318,000+ 个钱包参与，$ELN 已审计且将上所时间推迟至 2027，参与窗口过于拥挤，尚未达到极早期门槛，列为观察。）, @auralaunchorg（LitVM 上发射台，官号称主网临近但无具体 mint/开盘时间，先观察。）
- reject (29): @PythiaLlm（已发币(CA在bio)且产品已上线迭代至1.8，属已上线项目非极早期打新）, @Trinkle23897（个人号(OpenAI研究员)，非项目官号）, @INKpawnFi（已发币($PAWN)且协议已上线运行，属已上线项目）, @yydsbubble（个人KOL号，内容为项目点评与喊单，非项目官号）, @onchainbeliever（个人号，内容为日常闲聊与观点，非项目官号）, @y2kappa（Kamino联合创始人个人号，非新项目官号）, @zyang001（个人号，内容为参与他人mint/空投的零散记录，非项目官号）, @77Saunas（实体桑拿生意账号，与加密打新无关）, @poiThePoi（个人号，内容为日常闲聊，非项目官号）, @Treggs6（个人 KOL 号，做代币经济评论并推广 Seedplex 项目，并非项目自己的官方推特。）, @amiasmg（QED 投资合伙人个人号，属 VC 个人号，并非项目官方推特。）, @OnChainGm（已成为覆盖 58 条链的水龙头与跨链聚合工具，属于已上线基础设施，并非极早期打新。）, @RealFinOfficial（$ASSET 已于 4 月上线，并且有 34 家合作方；主网计划在 2027 年，属于已发币的成熟项目，不是极早期。）, @leftclickbuynft（NFT 艺术家/收藏家的个人号（clubz_fun 相关），并非新项目的官方发行推特。）, @QEDInvestors（金融科技 VC 机构号，仅发布行业研报，并非项目官方推特。）, @Bakxys（LayerZero Labs CBO 个人号，属于个人账号，并非项目官方发行号。）, @LayerZero_Labs（LayerZero 官方机构号，非极早期打新项目，无 mint/预售可参与。）, @FX100Perp（永续合约交易台已上线测试网并运营多周，属已上线产品非极早期打新。）, @blakecduncan（Alchemy 员工个人号，讨论智能账户与以太坊升级，非项目官号。）, @0xOBSlDlAN（加密资讯/行情解读 KOL 号，非项目官号，无 mint 或预售。）, @LoopScale（Solana 借贷协议已成熟运营，非极早期打新项目。）, @HalseyHuth（Moonpay/Paybox 团队成员个人号，讨论 x402 与 AI，非项目官号。）, @PayBox（AI agent 钱包产品已上线多平台，属成熟产品非极早期打新。）, @kleffew94（Coinbase 前员工个人号，讨论 agent 界面，非项目官号。）, @caleb_banister（LayerZero 联合创始人个人号，非项目官号，无打新信息。）, @arilitan（用户是前 LayerZero COO 的个人号，不是项目官号；最新原创停留在 6 月，且没有任何打新或参与入口。）, @omniriskio（AI 加密风险情报内容号，最新原创停在 6-13，半年未更新，且无代币、铸造或候补参与机制。）, @ZeroScanNet（它是 Zero 链的第三方独立区块浏览器，官号仍在活跃，但属于基础设施类项目，没有 mint、发币或可参与窗口。）, @dogdamassa（2022 年建号的老牌 DOG 生态 meme、符文项目，推文 4.7 万条，原创仅 1 条且无任何新 mint 或参与窗口。）
- 404/失效 (2): @Lift, @marygooneratne
- 软债探测：{"canton": "err", "glaze": 429, "tokenworks": "err"}
- 下一轮轮换 (R3707)：ufNext=2495, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['台子/Meme']
