# RESULT R3582

- 时间：2026-12-27 21:46 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 143（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 112.652 -> 112.648 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 3, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2479 -> 2529 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=59 nonNft=57 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=43)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=399, bytes=2976765)

## 新收录 (0 张)

- 无新增收录

## 观察 / 拒绝

- watch (4): @heysealai（AI agent钱包iOS私测，非打新/发射类，无代币预告）, @ArcanusNetwork（隐私协议极早期，正申请Arc/Circle grant，但无代币/mint/预售预告）, @TapeCrewApp（TapeOut生态FAB投票项目，官号有参与入口但极早期信息不足，暂列观察）, @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: DogeOS生态极早期发射台，官号已开放testnet创建代币，仍可参与）
- reject (30): @0xArkane（X增长/内容运营KOL，非打新项目官号）, @Lies88888（中文KOL/研究号，非项目官号）, @CuanAirdropCom（空投教程/搬运KOL，非项目官号）, @Airdropinsider_（空投资讯媒体号，非项目官号）, @0xShvkes（AI/DeFi研究KOL，非项目官号）, @Eliteonchain（DeFi教育/研究KOL，非项目官号）, @Whisper__7（内容创作者/社区KOL，非项目官号）, @FardeemM（个人开发者/投资人，非项目官号）, @miningunivers3（挖矿资讯/测评KOL号，非项目官号，无自有打新或挖矿产品可参与）, @paskywallet（已发币($Pasky)并上线运营的自托管钱包产品，非极早期未开盘项目）, @amiasmg（QED投资人个人号，非项目官号，无打新标的）, @RaccooonForge（个人开发者号，TapeCircle开源工具，非项目官号且非打新标的）, @unseendotmoney（已上线运营并有$22M交易量与代币销毁的隐私交易协议，非极早期）, @QEDInvestors（老牌VC机构官号，非打新项目，无参与入口）, @EaglyFi（Hyperliquid上的prop firm，已上线运营并有Season奖励，非极早期打新）, @Bakxys（LayerZero Labs CBO个人号，非项目官号，无打新标的）, @voutwallet（RGB 钱包已上线运营，非极早期打新项目）, @epayelysium（$EPAY 已上线 Uniswap v4 交易，非极早期）, @LayerZero_Labs（LayerZero 官方实体号，已发币老项目）, @blakecduncan（个人号，Alchemy 工程师，非项目官号）, @LoopScale（已上线借贷协议，老项目非极早期）, @HalseyHuth（个人号，Moonpay 员工，非项目官号）, @PayBox（已上线产品，AI agent 钱包，非极早期打新）, @kleffew94（个人号，x402 作者，非项目官号）, @caleb_banister（个人号，LayerZero 联创，非项目官号）, @arilitan（个人号，前 LayerZero COO，非项目官号）, @extendedapp（Perp DEX 已发币上线：XTEN 已完成空投、开启回购销毁与签名窗口，属成熟项目而非极早期，且官号无新 mint/预售预告。）, @omniriskio（时间线全为行情风险评论/观点帖，无产品开放、mint、白名单或任何可参与入口，不构成极早期打新机会。）, @mboilyETH（个人艺术家号，DMT-CENT 1/1 比特币生成艺术已开拍并成交（第 1、2 件），属个人号+已上线艺术品，非新打新项目。）, @Arietoshi（个人 Ordinals 艺术家号，Ordskul 1/1 与 Shielded @DigiGolds999 为已有收藏品进度更新，个人号且无新 mint/白名单预告。）
- 404/失效 (1): @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3583)：ufNext=2529, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['GO盘']
