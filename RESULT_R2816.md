# RESULT R2816

- 时间：2026-12-11 17:37 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 152（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 13.053 -> 12.902 | spendUsdEst≈0.1500
- smartFollow: {"calls": 18, "newHits": 1, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1583 -> 1633 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=51 nonNft=45 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=57)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=426, bytes=3209119)

## 新收录 (2 张)

- pumpolaunchpad｜PUMPO｜@PumpoLaunchpad｜台子/Meme｜focus:false｜links.x=https://x.com/PumpoLaunchpad｜Rise链多链发射台新官号，今日主网上线，极早期仍可参与发射。
- nockpadrh｜Nock｜@Nockpadrh｜台子/Meme｜focus:false｜links.x=https://x.com/Nockpadrh｜Robinhood Chain公平发射台官号，极新且发射/毕业流程仍可参与。

## 观察 / 拒绝

- watch (1): @OrdDropz（Ordinals 发射/市场台子官号，但近月原创仅1条(10月)、无自身新 mint 预告，先列观察）
- reject (31): @CreativeJack（个人创作者账号，仅预告机器人网红，无代币发行或打新信息，不符合收录标准。）, @MuseByMonday（艺术家个人账号，分享Pharos艺术创作，无代币发行或打新信息。）, @draper0x（创意工作室创始人个人账号，讨论AI内容创作，无代币发行或打新。）, @petertherock（个人数据科学家账号，发布Monad链上数据，无项目发行或打新信息。）, @carolinwend（Pantessa团队成员个人账号，推广应用但非项目官号，且无代币发行。）, @dawidsnyders（Kamino团队成员个人账号，Kamino已上线，无新代币发行或打新。）, @parkonchain（个人账号，分享链上分析，无代币发行或打新信息。）, @0xbenito_（个人账号，讨论AI与加密，无项目发行或打新信息。）, @kartojal（个人技术账号，讨论AI/GPU，无代币发行或打新信息。）, @nick_pennie（Helius联合创始人个人账号，Helius为成熟基础设施，无新代币发行。）, @LayerZero_Labs（LayerZero老项目官号，ZRO早已发币上线，不属极早期打新。）, @DuneFennec（0推文空号，无任何官方预告或项目信号。）, @GIWABYUPBIT（$GIWA代币已上线交易(MC约30-40万)，非未开盘极早期，已发币上线不收。）, @signyxtech（新币信号/情报工具，非可参与的打新项目，属工具类不收。）, @DeVinci__Bot（规则化喊单/信号机器人，发射台仅测试网未审计，非可直接参与极早期项目。）, @caleb_banister（LayerZero联创个人号，非项目官号且老项目不属极早期。）, @BitcoinPuppets（2022年老NFT项目社区号，已上线且非极早期可参与。）, @arilitan（LayerZero前COO个人号，非项目官号，老项目不属极早期。）, @amiasmg（QED投资人个人号，非项目官号，无打新预告。）, @lakzonevn（NFT mint日历聚合号，非项目官号，不建卡。）, @QEDInvestors（VC机构官号，非打新项目。）, @EtchytheAlpaca（Etchy吉祥物meme，已发币上线，非极早期可参与。）, @Bakxys（LayerZero CBO个人号，非项目官号。）, @blakecduncan（Alchemy员工个人号，非项目官号。）, @LoopScale（已上线DeFi借贷协议，非极早期新项目。）, @HalseyHuth（PayBox/MoonPay个人号，非项目官号。）, @PayBox（AI钱包产品已上线，非极早期打新项目。）, @omniriskio（AI风险情报工具，非打新项目，无发射预告。）, @zakk_okx（OKX 员工个人号，仅推广 X Layer 生态与行业看法，非极早期新项目官号）, @ryanzarick（LayerZero 联合创始人兼 CTO 个人号，老项目基础设施，非新项目官号）, @Frogtoshi_（Bitcoin Frogs 创作者个人号，老 NFT 项目，无新项目预告）
- 404/失效 (1): @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R2817)：ufNext=1633, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['台子/Meme']
