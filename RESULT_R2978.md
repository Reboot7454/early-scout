# RESULT R2978

- 时间：2026-12-15 04:10 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 141（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 5、五核心栏 KW 4、Mentions 4 + 候选复核 54）
- GetXAPI: balance_total 23.699 -> 23.519 | spendUsdEst≈0.1390
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 332 -> 382 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": false, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": false, "kwCore_CAS20": false, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=90 nonNft=84 | keywordSentToDs=17 | nonKwSentToDs=10 (probed=66)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=7 | dsFallback=false
- docsSynced: true (candidates=382, bytes=2839363)

## 新收录 (0 张)

- 无新增收录

## 观察 / 拒绝

- watch (1): @launchfog（官号定位 Solana Tor 隐私发射/交易平台且极早期，但 0 推文、无官网与任何参与入口，先列观察。）
- reject (26): @kokos_p0v（个人生活账号，推文均为日常内容，无任何项目定位或打新预告。）, @skysupersonic（Ordinals/Runes 个人观点号，仅评论行业，无自有项目或打新预告。）, @solmimie（Phantom 员工个人号，推文为生活与推广内容，无新项目发射。）, @qzxcle（Sentient 增长岗个人号，内容为自家博客推广，非新发售项目。）, @HeliusReview（加密新闻评论网站官号，属媒体内容号，无任何打新或参与入口。）, @CoralCore_（NFT DAO 欢迎成员加入，无 mint/预售或可参与的发射预告。）, @AB_geniuss（KOL 带货号，大量项目推广与返佣链接，非项目官方账号。）, @iq_eternal（已在 pump.fun 发币上线且产品开放，属已发币项目，不再收录。）, @0xundess（个人 NFT 代打/ACO 服务号，自述当前无 mint，非项目官方发射号。）, @bitflow（已是 Stacks 上主网多时的成熟 DEX（36k 粉、app 上线、限价单/活动运营中），非极早期可参与打新，也无官号新发 mint/预售预告。）, @CoinIntelOrg（以 Kaspa/BTC 行情与标准科普为主的自媒体研究号，属纯新闻解读类媒体，按规则不收。）, @GraniteBTC（2023 年即上线的 BTC 抵押借贷协议，现推 Points 忠诚度计划，属老项目运营而非极早期发射。）, @LayerZero_Labs（LayerZero 官方机构号，内容为 ZRO 财库增持声明，$ZRO 早已发币上线，非极早期。）, @caleb_banister（LayerZero 联创个人号，日常闲聊推文，个人号按规则不收。）, @VelarBTC（已上线并经历 PerpDEX 被盗事件的老项目，正处善后与补丁阶段，无早期参与窗口。）, @arilitan（前 LayerZero COO 个人号，几乎全为转推，属个人号，按规则不收。）, @one_bns（BNS 已是 Stacks 上运行多年的比特币域名项目（有产品、有代币经济宣传），非极早期可参与发行。）, @amiasmg（QED 合伙人个人号，内容为 fintech/AI 观点与播客，个人号按规则不收。）, @QEDInvestors（老牌 fintech 风投机构官号，内容为行业报告与播客，无任何早期发行或可参与机会。）, @ArkadikoFinance（2021 年上线、USDA 稳定币已运行的 Stacks 老 DeFi 协议，无新发币或任何极早期参与窗口，推文只是金库科普。）, @Bakxys（LayerZero Labs CBO 的个人号，内容是 ATLAS 已上线与合作官宣，属个人号且非早期打新。）, @blakecduncan（Alchemy 基础设施工程师的个人号，内容为抗量子签名与政策观察，无项目发行或官号级预告。）, @LoopScale（Solana 上已成熟运行的订单簿借贷协议，且连遭攻击与 Hylo 暂停事件，无新代币发行或早期参与窗口。）, @HalseyHuth（Moonpay/Paybox 成员的个人号，内容是 AI Agent 技术解读与其他项目喊单，非官号也无任何早期发行线索。）, @PayBox（面向 AI Agent 的钱包/支付产品已在 iOS、Android、Desktop、Web 全面上线，属成熟产品而非极早期发射，且无代币/白名单入口。）, @CelestiaOrg（该账号已明确迁移至 @Celestia，0 条推文、无任何项目动态，属休眠占位号。）
- 404/失效 (1): @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R2979)：ufNext=382, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['Elysium']
