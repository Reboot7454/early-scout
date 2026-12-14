# RESULT R2976

- 时间：2026-12-15 03:02 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 137（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 4、Mentions 4 + 候选复核 44）
- GetXAPI: balance_total 24.288 -> 24.109 | spendUsdEst≈0.1350
- smartFollow: {"calls": 18, "newHits": 14, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 232 -> 282 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": false, "kwCore_CAS20": true, "kwCore_GO盘": false, "kwCore_Elysium": true}
- keywordPromoted=90 nonNft=83 | keywordSentToDs=18 | nonKwSentToDs=4 (probed=66)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=22 | dsFallback=false
- docsSynced: true (candidates=383, bytes=2843411)

## 新收录 (0 张)

- 无新增收录

## 观察 / 拒绝

- watch (0): 无
- reject (42): @skysupersonic（Ordinals/Runes 生态 KOL 个人号，无新项目或可参与打新动作）, @solmimie（Phantom 员工个人号，日常闲聊，非项目官号）, @qzxcle（Sentient 增长员工个人号，内容为 AI/LLM 科普，非打新项目）, @kokos_p0v（个人生活号，无任何加密项目或打新内容）, @bitflow（Stacks 上已上线 DEX，老项目，非极早期）, @crypto_ninjas（加密新闻媒体号，非项目官号，CAS20 仅新闻解读）, @exominevip（太空挖矿游戏项目，游戏类按规则不收）, @GraniteBTC（已上线 BTC 借贷协议，老项目，非极早期）, @SaxAi_io（手机挖矿/邀请返利盘，已运行且带拉人头奖励，风险高）, @caleb_banister（LayerZero 联合创始人个人号，非项目官号）, @arilitan（个人号（前LayerZero COO），非项目官号，无打新/早期参与线索。）, @VelarBTC（已上线老项目（$VELAR、PerpDEX），且曾发生漏洞，非极早期可参与打新。）, @one_bns（Stacks上已运营的BNS身份项目，产品已上线，非极早期新发行。）, @amiasmg（QED投资人的个人号，非项目官号，无打新线索。）, @QEDInvestors（风投机构官号，非项目打新官号，内容以行业研究为主。）, @Bakxys（LayerZero CBO个人号，非项目官号；LayerZero已成熟上线，非极早期。）, @ArkadikoFinance（Stacks上已上线稳定币协议（USDA），运行多年，非极早期新发行。）, @LayerZero_Labs（LayerZero Labs公司官号，但ZRO已上线且项目成熟，非极早期可参与。）, @blakecduncan（Alchemy个人账号，非项目官号，无早期打新线索。）, @LoopScale（Solana上已运营借贷协议，产品成熟且曾遭攻击，非极早期。）, @HalseyHuth（个人号（MoonPay/PayBox 员工自述），非项目官号，且无任何 mint/预售或新发射预告。）, @PayBox（AI Agent 钱包/卡基础设施产品，已全平台上线（iOS/Android/Desktop/Web），无代币或 mint/预售公告，属基础设施且已成型。）, @skysupersonic（Ordinals/Runes 圈 KOL 个人号，内容为观点与维权，无项目发射。）, @solmimie（Phantom 商务负责人个人号，日常闲聊为主，非项目官号。）, @qzxcle（SentientAGI 增长员工个人号，内容为博客/工具分享，非发射官号。）, @kokos_p0v（纯个人生活号（虽被 alpha-1 频道关注），无项目定位、无官网、无任何发射/预热内容。）, @bitflow（Stacks 上比特币 DEX 老项目，产品已上线并做积分活动，非极早期新发射。）, @crypto_ninjas（加密媒体/研究频道，仅搬运新闻（含 CAS20 解读），按规则新闻科普媒体不收。）, @exominevip（太空采矿链游（$CLM Fair Launch 仍为 upcoming batches），按规则『游戏』不收，且未给出具体开盘时点。）, @GraniteBTC（比特币抵押借贷老项目，已上线并运行积分计划，非极早期新发射。）, @SaxAi_io（手机挖矿+邀请返佣型项目，$SXX 应用内挖矿已运行、奖励与 Visa 卡推广为主，属已运行的高风险返佣盘而非极早期打新。）, @caleb_banister（LayerZero 联合创始人个人号，仅零星闲聊，非发射官号。）, @arilitan（前 LayerZero COO 个人号，原创极少，无项目发射。）, @VelarBTC（比特币 DeFi 老项目，已发币且 PerpDEX 曾遭攻击停摆，非极早期。）, @one_bns（Stacks 上 BNS 域名老项目，产品已运行，无新发射。）, @amiasmg（QED 合伙人个人号，金融科技评论，与 LayerZero/打新无关。）, @QEDInvestors（风险投资基金机构号，发布行业报告，非项目发射方。）, @Bakxys（LayerZero 高管个人号，仅产品与合作表态，非新发射官号。）, @ArkadikoFinance（Stacks 上 USDA 稳定币老项目，已上线运行，无新发售。）, @LayerZero_Labs（LayerZero 主体官方号，$ZRO 已发行，仅公告回购，非极早期新发射。）, @blakecduncan（Alchemy 工程师个人号，议题为量子安全/政策，无项目发射。）, @LoopScale（Solana 上信贷市场老项目，已上线且近月遭攻击暂停部分金库，非极早期。）
- 404/失效 (1): @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R2977)：ufNext=282, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['台子/Meme']
