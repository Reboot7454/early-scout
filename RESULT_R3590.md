# RESULT R3590

- 时间：2026-12-28 01:45 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 140（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 112.445 -> 112.445 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 5, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2879 -> 2929 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=65 nonNft=62 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=40)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=402, bytes=2982433)

## 新收录 (3 张)

- xlq20lab｜XLQ-20 Lab｜@XLQ20Lab｜打新｜focus:false｜links.x=https://x.com/XLQ20Lab｜X Layer 上极早期后量子铭文协议官号（1 关注/1 推文），公告 fair mint 仍可参与，符合官号+极早期两门槛。
- broketobuiltai｜Broke to Built AI｜@Broketobuiltai｜台子/Meme｜focus:false｜links.x=https://x.com/Broketobuiltai｜官号开放 waitlist（仍可参与）并预告公开自建发射台，属极早期发射台类项目，按新门槛收录。
- xterminalfun｜Xterminal｜@Xterminalfun｜台子/Meme｜focus:false｜links.x=https://x.com/Xterminalfun｜X Layer 上极早期非托管交易终端，官号宣布已上线，仍处早期

## 观察 / 拒绝

- watch (2): @foodchainink（极早期项目官号有官网与定位，但时间线0条、无任何预告或mint信息，暂列观察）, @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: DogeOS 生态极早期发射台，测试网已开放可创建代币，官号持续发布进展）
- reject (29): @direkturcrypto（KOL/个人号，内容为AI与行情观点，无项目官号预告）, @tradeunseeno（$UNSEE 已发币并有链上地址与产品上线，属已上线项目）, @DimkatG（大使/KOL号，内容为多项目推广与积分季，非项目官号）, @CLR_Fomo（个人交易观点号，无项目官号预告）, @graykevinb（个人开发者号，讨论搜索/游戏，非加密打新项目）, @yalamega（Collab Manager/社区推广个人号，非项目官号）, @eaziofweb3（NFT抽奖KOL个人号，非项目官号）, @SodiumL2（内容为转推与第三方项目介绍，无自有项目预告）, @0xArkane（X增长服务/创作者KOL号，非加密打新项目）, @hypurrworld（3D 社交世界/游戏项目，免费游玩且无 mint 或代币发行，按规则游戏类不收。）, @amiasmg（QED 风投合伙人个人号，非项目官方推特，属个人/KOL 类不收。）, @satflow（2023 年即上线的 Ordinals 交易/借贷成熟平台，已发币与产品化，非极早期。）, @LuKy_ZeRo（个人刷测试网/撸毛账号，非项目官方推特。）, @Ember_CRO（$EMBR 已发币并在 Cronos 上线，Inferno V2 与 EmberChain 测试网运行中，非极早期打新。）, @Hyperliquid_ES（西语 Hyperliquid 资讯/社区号，非项目官方推特，属媒体社区类不收。）, @QEDInvestors（风投机构官方号，非打新项目，仅发 fintech 行业报告。）, @ord_net（已上线的 Ordinals 全链聚合/交易枢纽，无任何新 mint 或预售动作，非极早期。）, @PlayMintXYZ（已发币 $PLAY 并上线运行，属游戏项目，不符合极早期打新门槛）, @entropyIO（已上线交易平台并完成融资，属成熟项目，非极早期）, @Bakxys（LayerZero Labs CBO 个人号，非项目官号）, @Ordinal_io（老项目，长期运营的 Ordinals 市场，非极早期）, @LayerZero_Labs（LayerZero 官方实体号，成熟基础设施项目，非极早期）, @trygamma（老项目，长期运营的 Bitcoin 创作者平台，非极早期）, @Outcomexyz（已上线运行的预测市场平台，属成熟项目，非极早期）, @612ceros（KOL 个人号，发布行情分析内容，非项目官号）, @Borsa_HL（Hyperliquid 前端已稳定运行并已完成第 24 周积分分发，属成熟产品而非极早期可参与项目。）, @blakecduncan（Alchemy 工程师个人号，只发技术观点与以太坊讨论，非项目官号也无任何发行计划。）, @asxn_r（数字资产研究机构与验证者服务号，只发 Hyperliquid 数据研报，无自有发行或参与机会。）, @HLglobal_（Hyperliquid 社区媒体/播客（HL Radio）与活动号，非项目官方也无任何发行计划。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3591)：ufNext=2929, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['挖矿']
