# RESULT R3032

- 时间：2026-12-16 06:59 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 139（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 11.049 -> 10.897 | spendUsdEst≈0.1370
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 3032 -> 3082 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=53 nonNft=47 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=44)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=401, bytes=2849300)

## 新收录 (3 张)

- gobagwork｜Bagwork｜@gobagwork｜台子/Meme｜focus:false｜links.x=https://x.com/gobagwork｜极早期官号（tw=4）自宣 Bagwork 发射台已上线并付费 Dexscreener，仍可参与。
- fade-capital｜Fade｜@fade_capital｜台子/Meme｜focus:false｜links.x=https://x.com/fade_capital｜极早期官号（tw=25）自宣 $FADE 发射台已上线并解释 bonding curve，仍可参与。
- usegivest｜Givest｜@usegivest｜台子/Meme｜focus:false｜links.x=https://x.com/usegivest｜极早期官号自宣 Givest 在 PonsV3 重新上线并预告 iPhone App，仍可参与。

## 观察 / 拒绝

- watch (2): @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 极早期官号（tw=3）自宣 DogeOS 上可编程发射台 PAWUP，官号预告即将上线，仍可参与。）, @Dog_Planet_ERC（这是 2021 年起运营的老项目：DPC/DPS 代币已在 Base 流通，DOGEVerse NFT 可凭持有 10 万 DP 或销毁 DPS 获得 mint pass；没有由官号确认的新开盘钟点或时间窗口，因此暂列入观察。）
- reject (29): @plumberBill_（个人号，仅转发/玩梗，无项目官号或可参与打新信息）, @yizzle_ev（预测市场交易员个人号，招聘/生活内容，非项目官号）, @sigdonator（预测市场交易员个人号，无项目官号或打新预告）, @1stprompt（AI 开发者个人号，讨论开源模型，非项目官号）, @thisisan_dy（个人号，仅转发他人 whitelist 链接，非项目官号）, @getmintmoney（支付公司官号，已运营产品，非极早期打新项目）, @lauradang0（个人号，招聘/生活内容，非项目官号）, @ibmcrypt_sol（KOL/剪辑号，全部转推，无项目官号内容）, @_b33ts（个人号，生活/玩梗内容，非项目官号）, @CyberRektruck（韩语 KOL/分析号，讨论已上线代币，非极早期项目官号）, @TAVEXAMINI（已上线 Google Play 的挖矿游戏，非极早期打新项目，属游戏类不收。）, @LayerZero_Labs（LayerZero 官方机构号，已发币 ZRO，非极早期打新。）, @realfi_co（已上线稳定币与质押产品（sUSDrf 市值 3M+），非极早期打新。）, @crypto_ninjas（新闻研究媒体号，非项目官号，不收。）, @caleb_banister（LayerZero 联合创始人个人号，非项目官号，不收。）, @arilitan（LayerZero 前高管个人号，非项目官号，不收。）, @ereborbank（这是持牌商业银行，资产超 80 亿美元，并非加密打新项目，也没有任何铸造或开盘窗口。）, @baltexio（产品已上线运营多年，支持 10,000+ 个代币跨 200+ 条链，个人账户也已有返现，不属于极早期仍可参与的打新项目。）, @QuantumCats（这是 Taproot Wizards 生态中已上线并可在 Wizard Portal 直接购买的比特币 NFT 合集，属于老项目，并非极早期。）, @Bitcoin_Punks_（这是 2023 年就已完成铭刻，并已转入长期二级流通的 10k 比特币铭文合集，属于老项目，无新铸造窗口。）, @QEDInvestors（这是全球金融科技风险投资机构，发布行业报告和活动预告，并非加密打新或发射台项目。）, @bitcoinshroom（这是 2023-2024 年就已完成的比特币铭文艺术合集，属于老项目，目前仅做社群内容发布，没有可参与的新铸造。）, @Bakxys（这是 LayerZero Labs CBO 的个人账号，只转发公司 ATLAS、合作进展等动态，不是可参与的一级市场项目号。）, @blakecduncan（这是 Alchemy 工程师的个人账号，主要讨论钱包签名、Glamsterdam 分叉等技术话题，不是项目官号，也没有发行可参与的代币。）, @amiasmg（这是 QED Investors 合伙人的个人账号，只发 VC 与 fintech 观点，不是加密打新项目，也没有任何可参与机会。）, @LoopScale（已上线运行的 Solana 借贷协议，非极早期，无新发行或可参与入口）, @nomorelabs（成熟 Ordinals/链上艺术集体，新系列已宣布延期到明年且无当前参与入口）, @HalseyHuth（个人身份账号，仅推第三方项目与招聘，无自有项目预告）, @miex_one（已上架 App Store/Play 的成熟加密 App 推广号，无代币发行预告）
- 404/失效 (1): @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3033)：ufNext=3082, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['GO盘']
