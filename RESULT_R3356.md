# RESULT R3356

- 时间：2026-12-23 01:31 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 140（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 116.597 -> 116.594 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 8, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 530 -> 580 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=51 nonNft=50 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=42)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=363, bytes=2884999)

## 新收录 (1 张)

- mim-on-inkk｜Mim (on Ink)｜@Mim_on_inkk｜台子/Meme｜focus:false｜links.x=https://x.com/Mim_on_inkk｜Ink 链极早期 $mim meme 项目官号，12-22 新建、正支付 DEX/蓝标上池，仍可参与。

## 观察 / 拒绝

- watch (2): @PRH_Labs（官网在线的极早期项目号，但 0 推文、无任何预告或参与方式，先列观察。）, @StarkQuanta（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 官号 12-08 才建、仅 31 粉的 Starknet 无许可 NFT 发射台，主网已 LIVE 且 Genesis 可 mint，属极早期且仍可参与。）
- reject (31): @Bubbles__Queen（个人生活/咖啡分享号，与加密打新项目无关。）, @Bruhbears985（个人 KOL  commentary，讨论 Variational 等第三方项目，非项目官号。）, @lochie_sol（DeFi 分析师/空投农民个人 KOL 号，非项目官方。）, @00GabrieI（个人号，以转推与零散空投测算为主，非项目官号。）, @nevershamimg（个人成长/打卡号，偶尔推荐 Vistara Labs 领角色，非该项目官号。）, @mino_147（Web3 内容创作者个人号，科普/交易心得，非项目官方。）, @maude1x（创始人个人号推广自家 AI 社交产品 goDiverge，非加密打新项目。）, @glz916（低粉个人号，内容为 Spark/MemeCore/SGOLD 推荐链接，非项目官号。）, @amiasmg（QED 合伙人个人号，仅转推与投资观点，无项目官号预告）, @100（营销/AI 观点个人号，无加密项目官号预告）, @xyz_pingan（中文 KOL 段子号，讨论已上线 Tapeout/BEM，非极早期官号）, @CubaneSpace（加密企业链基础设施，官网已上线且无 mint/预售预告，属基础设施不收）, @jimrisner（SaaS 创始人个人号，与加密打新无关）, @QEDInvestors（风投机构官号，仅行业报告与观点，无项目预告）, @RollAMate（EVVM 基础设施已运行多年，无 mint/预售预告，属基础设施不收）, @mintmeproject（2018 年已上线交易所/发币平台，老项目不收）, @Bakxys（LayerZero CBO 个人号，仅转推与观点，无新项目预告）, @Testnetly（测试网聚合媒体号，非项目官号，无自身 mint/预售）, @LayerZero_Labs（ZRO 早已发币、LayerZero 属成熟项目非极早期；且该号 fwing=0 仅 2 条推文，疑似仿冒副号。）, @blakecduncan（个人号（Alchemy 工程师，前 ZeroDev/EF），非项目官号，也无任何打新或 mint 预告。）, @hackhackai（Solana 生态 AI 安全审计服务商，仅有免费 preaudit 促销，无代币或 mint 预告，属基础设施服务。）, @usebido（采购 SaaS 创业公司（拿 Colosseum 25 万美元投资），仅产品与融资动态，无代币分发或 mint 预告。）, @LoopScale（Solana 链上信贷协议已成熟运营（金库、借贷、Earn 均在跑），非极早期且无新代币发行或 mint 预告。）, @HalseyHuth（个人号（Moonpay/PayBox 成员、Superteam Ranger），内容为行业评论与个人推荐，非项目官号。）, @PayBox（面向 AI Agent 的钱包产品已在 iOS/Android/桌面/网页全端上线，4.5 万粉，非极早期且无代币或 mint 预告。）, @QRLedger（2017 年即上线主网的老项目，$QRL 早已流通，与极早期打新无关。）, @kleffew94（个人号（x402 联合作者、前 Coinbase/Replit），内容为 AI 与产品体验分享，非项目官号。）, @bittensor（Bittensor（TAO）是已发币上市的老项目，官号本轮 20 条全部为转推且没有新预告，因此不收录。）, @caleb_banister（这是 LayerZero 联合创始人 Caleb Banister 的个人账号，只发 meme 和短链，属于个人账号，不收录。）, @PQabelian（Abelian（$ABEL）是 2022 年起已发币上市的老量子抗性 PoW 链，当前只做科普和社区运营，因此不收录。）, @arilitan（Ari Litan 是前 LayerZero COO 的个人账号，原创极少且无项目预告，因此不收录。）
- 404/失效 (1): @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3357)：ufNext=580, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['台子/Meme']
