# RESULT R3042

- 时间：2026-12-16 12:29 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 141（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 152.352 -> 152.2 | spendUsdEst≈0.1390
- smartFollow: {"calls": 18, "newHits": 7, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 415 -> 465 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=48 nonNft=43 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=46)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=407, bytes=2860728)

## 新收录 (2 张)

- kestrel-chain｜Kestrel｜@kestrel_chain｜台子/Meme｜focus:false｜links.x=https://x.com/kestrel_chain｜昨日创建的极早期后量子公链官号，公共网、水龙头、Web/安卓钱包与链重放工具均已开放，仍可参与测试。
- rune4663｜Rune4663｜@rune4663｜台子/Meme｜focus:false｜links.x=https://x.com/rune4663｜官号极早期（注册次日、粉丝19），自建 Robinhood Chain 发射台 V1 今日主网首日、合约与代码全部公开，仍处可参与阶段。

## 观察 / 拒绝

- watch (2): @halfandhalfart（极早期双人共绘社交应用、官网与代币均已上线，但 $HALF 已发币且无新增打新/预售窗口，先列观察。）, @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: DogeOS 生态极早期 Launchpad（粉丝31、注册约 1 个月），官号连发预告视频称即将上线，处于测试网可参与阶段。）
- reject (30): @delightfulai（a16z Speedrun 参投的 AI 科研模拟初创，只有 1 条融资推文，无任何加密/发币线索。）, @Noho_Labs（多肽医疗护理公司今日正式上线，属传统医疗服务，无加密或代币化线索。）, @theanantpai（General Catalyst 投资人个人号，内容为 AI×生物投研观点，非项目官号。）, @ManifestHQ（AI 评测工具（eval-driven development）初创官号，获 a16z 等支持，非加密项目。）, @yizzle_ev（预测市场体育交易员个人号，正在招交易员，非项目官号。）, @sigdonator（预测市场交易员个人号，仅发会议与播客感想，非项目官号。）, @1stprompt（AI 开发者个人号，讨论开源模型与越狱/审查话题，非加密项目。）, @thisisan_dy（个人号，仅转贴第三方 The Notties free mint 邀请链接，官号本身无任何项目预告。）, @perptools（2024 年成立、5.5 万粉的成熟永续 DEX，已上线 LayerZero ATLAS 正常运营，非极早期打新标的。）, @realfi_co（2024 年成立、产品已上线并有 $3.2M 市值的 RWA 稳定币质押项目，属成熟运营，非极早期可参与。）, @crypto_ninjas（媒体/研究资讯号，转发新闻与解读，非项目官方号，也不存在可参与的发行。）, @LayerZero_Labs（LayerZero 公司机构号，ZRO 早已发币，仅发布资产负债表回购公告，非打新标的。）, @caleb_banister（LayerZero 联合创始人的个人账号，非项目官方号，无任何发行或参与窗口。）, @ereborbank（持牌美国银行，总资产超 80 亿美元，属传统金融机构，不符极早期新收录条件。）, @baltexio（2025 年上线、推文 1.4 万的隐私跨链兑换平台，产品已正式运营，非极早期首发。）, @arilitan（前 LayerZero COO 的个人账号，推文极少且为转推，非项目官方号。）, @amiasmg（QED 投资合伙人个人号，只转发和发布创投观点，无项目官方预告。）, @Dog_Planet_ERC（2021 年就存在的老游戏、NFT 项目，且已发币 DPC、DPS 并已上线，不是极早期。）, @QEDInvestors（老牌 fintech 风投机构官方号，只发布行业报告和观点，无任何可参与的发行。）, @nomorelabs（2023 年即存在的链上艺术集合体，且本轮明确把 Comrades of the Hood 推迟到明年，当前无 mint。）, @Bakxys（LayerZero Labs CBO 的个人账号，只转发和评论，不是项目官方打新号。）, @blakecduncan（Alchemy 工程师个人号，讨论 post-quantum 与 bundler，不是项目官方预告。）, @LoopScale（2021 年创建的老牌 Solana 借贷协议，已上线运营并曾遭攻击、仍在恢复中，非极早期打新。）, @HalseyHuth（MoonPay、PayBox 团队成员的个人账号，只发布推荐与观点，不是项目官方号。）, @PayBox（2024 年即上线的 AI agent 钱包产品，全端可用，属于已上线成熟产品，不是极早期打新。）, @flarememecoins（Flare 链上数据与 meme 币核查类自媒体账号，只做数据播报，不是项目官方打新。）, @omniriskio（AI 加密风险情报/巨鲸追踪工具号，无代币、无 mint 或预售预告，也非发射台，且 6 月后停更，不符合官号+极早期可参与门槛。）, @MaHaDi71Dm（个人 KOL 引流号，内容为第三方 free mint 汇总、免费抽签与 ave.ai 返佣推广，非项目官号，按个人号/KOL 规则不收。）, @ryanzarick（LayerZero 联合创始人兼 CTO 的个人账号，不是新项目官号；其中提到的 Zero 链与 ATLAS 已上线，没有处于极早期、仍可参与的打新窗口。）, @AnchorWatch（由 2022 年建号、已运营多年的比特币托管保险机构（Trident Vault、Lloyd's 承保、白标托管）并非极早期，也没有 mint 或预售，属于基础设施，不收。）
- 404/失效 (1): @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3043)：ufNext=465, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['GO盘']
