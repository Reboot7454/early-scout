# RESULT R3534

- 时间：2026-12-26 21:46 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 143（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 113.73 -> 113.724 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 79 -> 129 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=47 nonNft=45 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=43)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=430, bytes=3014480)

## 新收录 (4 张)

- zkorehq｜ZKore｜@ZKoreHQ｜打新｜focus:false｜links.x=https://x.com/ZKoreHQ｜BNB Chain 零知识隐私层极早期官号（tw=21、fwing=19），有官网与主网产品预告，仍处早期可参与。
- otzdesk｜OTZ desk｜@OTZdesk｜打新｜focus:false｜links.x=https://x.com/OTZdesk｜Zcash 隐私 OTC 台极早期官号（tw=43、fwing=0），有官网与产品预告，仍处早期可参与。
- useaigo｜Aigo Agents｜@useaigo｜台子/Meme｜focus:false｜links.x=https://x.com/useaigo｜极早期官号（tw=55、fwing=6）持续发布 Base 上 x402 代理支付产品更新，仍可参与，符合极早期收录。
- sirius-srt｜Sirius Network｜@Sirius_SRT｜挖矿｜focus:false｜links.x=https://x.com/Sirius_SRT｜极早期项目官号，官号明确预告 2027-01-12 启动 SRT 生态贡献计划与上线，仍可参与。

## 观察 / 拒绝

- watch (1): @myrenfinance（极早期支付产品（tw=3、fwing=2），但已在 Tempo 上线运行，非打新/未开盘项目，暂列观察。）
- reject (29): @0xRohitz（个人 NFT alpha KOL，主推已上线 Velcorians staking，非极早期新项目官号。）, @notkaifx_（个人 AI 工具博主，分享免费订阅/工具，非加密打新项目。）, @Sanity（Freenet 创始人个人号，老牌去中心化网络项目，非新加密打新。）, @UnderDogXmm（中文 meme 叙事 KOL，发新闻/隐私话题，非项目官号。）, @0xPerth_（个人号，仅提及 @fomo 服务，无新项目发行信息。）, @AdamKnees（AI 数据基础设施从业者个人号，非加密打新项目。）, @mynameisyahia（Context.dev 创始人个人号，明确拒绝加密项目合作。）, @wenhaocha1（Princeton 博士生 AI 研究个人号，NanoQuant 为实验非发行项目。）, @ArthurConmy（Anthropic 研究员个人号，AI 对齐话题，非加密项目。）, @didi_xbt（加密 KOL/项目创始人个人号，发 AI 工具与安全内容，非新发行。）, @ThalerFinance（Solana 市场中性收益产品，已上线私募 beta 且明确无代币，属已上线收益/挖矿类，非极早期打新。）, @tenoninfra（稳定币支付基础设施公司，已与 GMGN/Webot 合作上线，属基础设施类，非极早期打新。）, @amiasmg（QED Investors 合伙人个人号，非项目官号，属个人/VC 号。）, @lakzonevn（NFT mint 日历/聚合 KOL 号，非项目官号，且多为第三方 mint 汇总。）, @QEDInvestors（传统 fintech VC 机构号，非加密打新项目。）, @CanaryFunds（数字资产 ETF/信托发行商，已上线多只 ETF，属老项目/机构产品，非极早期打新。）, @Bakxys（LayerZero Labs CBO 个人号，非项目官号，且 LayerZero 已发币上线。）, @LayerZero_Labs（LayerZero 官方实体号，已发币上线，非极早期打新项目。）, @clanker_world（成熟发射台官号（fol=37702、tw=57539），已上线运营，非极早期。）, @hashdex（加密 ETF 资管机构官号，非打新项目。）, @MynerBtcMine（代币已在 Solana/Raydium 上线交易，属已发币项目，非极早期。）, @blakecduncan（个人号（Alchemy 工程师），非项目官方号。）, @LoopScale（已上线运营的借贷协议官号，非极早期打新项目。）, @HalseyHuth（个人号（Moonpay/Paybox 成员），非项目官方号。）, @PayBox（已上线产品官号（iOS/Android/Web 可用），非极早期打新项目。）, @kleffew94（x402 共同作者个人号，非项目官号，无 mint/预售或可参与入口）, @caleb_banister（LayerZero 联创个人号，ZRO 早已发币上市，非极早期新项目）, @arilitan（前 LayerZero COO 个人生活/投资号，无项目官号公告与参与入口）, @omniriskio（风险情报内容号，官号只发市场格言，无 mint、预售或参与入口）
- 404/失效 (1): @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3535)：ufNext=129, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['打新']
