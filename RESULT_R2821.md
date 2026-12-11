# RESULT R2821

- 时间：2026-12-11 20:07 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 151（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 12.219 -> 12.06 | spendUsdEst≈0.1490
- smartFollow: {"calls": 18, "newHits": 2, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1833 -> 1883 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=45 nonNft=40 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=56)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=431, bytes=3191807)

## 新收录 (3 张)

- jennerchain｜JennerChain｜@jennerchain｜台子/Meme｜focus:false｜links.x=https://x.com/jennerchain｜BNB CAS20/BEP-703生态极早期EVM rollup并自带CAS20发射台，仍可参与
- voltraonchain｜Voltra｜@VoltraOnChain｜打新｜focus:false｜links.x=https://x.com/VoltraOnChain｜极早期官号(1条推/当日建号)发布公平发行预告，无预售仍可参与。
- onelaunchpadapp｜One｜@OneLaunchpadApp｜台子/Meme｜focus:false｜links.x=https://x.com/OneLaunchpadApp｜极早期memecoin发射台官号(低粉新号)，预告新功能即将上线仍可参与。

## 观察 / 拒绝

- watch (1): @medialane_io（Starknet运营中NFT市场+发射台，无新开盘事件，列观察。）
- reject (30): @wbybtc（个人交易大V号，非项目官号，仅在喊单已有 meme 币）, @dawidsnyders（Kamino团队个人号，非新项目官号，Kamino已是成熟DeFi）, @parkonchain（Cosmostation联创个人号，分享链上观察，非新项目官号）, @0xbenito_（前BNB/Mantle成员个人号，发观点与Ethena推广，无新盘）, @kartojal（Polymarket开发者个人号，西语AI/硬件内容，非项目官号）, @nick_pennie（Helius联创个人号，基础设施已成熟，非打新）, @0xSehaj（Veranta已公开发币并持续回购，个人号推广成熟项目）, @CreativeJack（个人创作者号，机器人网红预热，无加密打新/铸造信息）, @qwerky8888（个人农场/交易号，无项目官号或新盘）, @Dogepay_DRC20（DRC-20 老项目，DPAY 已上线并持续运营，非极早期可参与打新。）, @FireblocksHQ（老牌托管基础设施，非极早期代币项目。）, @pennywhaleio（PENNY 已上线 277 天并每日报价，非极早期。）, @DuneFennec（0 推文、无简介与官网，无法确认官号预告或可参与项目。）, @flarememecoins（Flare meme 信息/数据账号，非项目官号发行，且内容为链上解读。）, @BitcoinPuppets（2022 年老 NFT 社区账号，非极早期打新。）, @NoosProtocol（NOOS 已上线并运行主网排放/生态，非极早期。）, @zimawallet（Sui 钱包基础设施，非代币首发/打新项目。）, @DeVinci__Bot（交易喊单机器人/工具，非极早期代币发行；Elysium 仅测试工具，不收。）, @newonpolsia（AI 平台新用户广播号，非加密打新项目。）, @lakzonevn（第三方每日mint汇总/日历聚合号，非项目自有官号，不收。）, @Qsantabald（已发币上线meme($QSANTA已附合约)，非未开盘早期项目。）, @Rocky_exchange（Canton上已上线交易/流动性交易所，属成熟DeFi基础设施。）, @Larpcheckbot（链上筛查/交易Bot工具并已发币，属基础设施非早期打新。）, @Frogtoshi_（老牌Ordinals合集Bitcoin Frogs创作者个人号，非早期打新。）, @Firelightfi（Flare上已上线DeFi保险/覆盖协议，属成熟基础设施非早期打新。）, @ConnorSullie（Firelight团队成员个人号，非项目官号。）, @DX_VAI_（加密 KOL 账号，仅为 @TapeOutWorld/$BEM 做推广，非项目官方号）, @ZORI4354（Normies NFT 内 AI 代理叙事号，非独立新项目官方发行号）, @HODLcat27（极低粉个人 Meme 刷屏号，bio 仅贴 Solana 地址，非项目官方号）, @anakintrading94（散户交易者/KOL 账号，点评 Elysium 项目，非项目官方号）
- 404/失效 (2): @YessahBlessahC, @Rocky_
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R2822)：ufNext=1883, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['台子/Meme']
