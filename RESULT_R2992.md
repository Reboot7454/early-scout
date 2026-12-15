# RESULT R2992

- 时间：2026-12-15 10:55 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 149（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 64）
- GetXAPI: balance_total 20.217 -> 20.034 | spendUsdEst≈0.1470
- smartFollow: {"calls": 18, "newHits": 4, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1032 -> 1082 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=71 nonNft=64 | keywordSentToDs=22 | nonKwSentToDs=10 (probed=58)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=2 | dsFallback=false
- docsSynced: true (candidates=374, bytes=2815001)

## 新收录 (2 张)

- attesta｜Attesta｜@attesta_｜打新｜focus:false｜links.x=https://x.com/attesta_｜极早期官号持续发布 GPU 验证层开发进展与官网改版，属可参与的基础设施早期项目。
- qasednetwork｜Qased Network｜@QasedNetwork｜打新｜focus:false｜links.x=https://x.com/QasedNetwork｜8 天新号抗量子 L1，$QSD 12/12 已上线 Solana 且无预售，公共测试网与水龙头临近仍可参与。

## 观察 / 拒绝

- watch (3): @outrun_market（官号仅6条且全为转推，无任何原创预告或官网内容，无法确认项目自身在推进。）, @getponte（官号发布 $Ponte 生态介绍与视频，但无明确 mint/预售/白名单预告，暂列观察。）, @TollyLabs（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 比特币原生 RGB 发射台在 signet 上线开放测试，仍可参与且未主网发币，属极早期发射台。）
- reject (27): @velvetcomputer（$VVET 已上线 Robinhood Chain 并完成两次销毁，属已发币上线项目，非极早期。）, @abitzamines（个人 KOL 号，内容为替 BloxBroker 做社区分配宣传，非项目官方号。）, @Oliver6768（个人 CEO 号，内容为 ConvergeAI 产品宣传，非加密打新项目官号。）, @0xhimark（个人号，内容为 milady 图片与闲聊，无项目官方预告。）, @realfi_co（RealFi 稳定币已上线并有 $3.2M 市值与 APY 数据，属已发币老项目。）, @Jun__Yoo（个人研究员号，内容为行业观察与文章，非项目官方号。）, @AliHamza3389（个人 KOL 号，推广已 bonding 的 meme 代币，非项目官方号。）, @LayerZero_Labs（LayerZero 公司财库号，$ZRO 早已上线，仅发增持公告，无新发行可参与。）, @bitflow（2022 年起运营的 Stacks 上成熟 BTC DEX，无新发行或极早期机会。）, @crypto_ninjas（加密新闻媒体号，多发 CAS20 等标准科普解读，按规则媒体/KOL 号不收。）, @pantheonvaults（产品已上线运营（90+ Creator Index Vaults、$LNOC 等），非极早期新发行。）, @caleb_banister（LayerZero 联创个人号，非项目官号，且 LayerZero 已成熟发币。）, @GraniteBTC（已上线 BTC 借贷协议，2025 年起推行积分计划，属成熟老项目。）, @arilitan（个人号（前 LayerZero COO），非项目官号，无新发行信息。）, @amiasmg（QED Investors 合伙人个人号，风投人士观点为主，非项目方。）, @QEDInvestors（老牌 fintech 风投机构（2016 年起）发内容/播客，非可参与的极早期打新项目。）, @VelarBTC（2023 年比特币 DeFi 老项目，$VELAR 已流通且爆发过 PerpDEX 漏洞事件，不符合极早期条件。）, @Bakxys（个人号（LayerZero Labs CBO Simon Baksys），非项目官方号。）, @one_bns（2023 年以来的 Stacks 比特币域名身份项目，产品已长期运营，属基础设施且非极早期。）, @blakecduncan（个人号（Alchemy 区块链基础设施工程师），非项目官方号。）, @ArkadikoFinance（2021 年 Stacks 稳定币老项目，USDA 已长期运行，不符合极早期。）, @LoopScale（2021 年成立的链上信贷老项目，已上线且有安全事件，非极早期打新。）, @HalseyHuth（个人号（MoonPay/PayBox 建设者），非项目官方号。）, @PayBox（2024 年成立、已在 iOS/Android/Web 全面上线的 AI 钱包产品，属基础设施且非极早期。）, @omniriskio（加密风险情报/分析工具号，只有内容营销推文，无任何早期可参与的发行或预告。）, @PinkBrains_io（2023 年建号的老牌 DeFi 研究/创作者工作室，内容为周报与文章，官号没有任何 mint/预售/极早期参与动作，属媒体与研究号。）, @zkcodex（2021 年建号、产品已成熟上线的多链钱包追踪与任务工具，属工具/基础设施，近期仅为功能迭代，无 mint、预售或极早期参与入口（GIWA Sepolia 仅水龙头）。）
- 404/失效 (2): @giwa, @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R2993)：ufNext=1082, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['GO盘']
