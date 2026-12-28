# RESULT R3616

- 时间：2026-12-28 14:46 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 150（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 111.858 -> 111.856 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 2, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1062 -> 1112 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=51 nonNft=50 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=50)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=427, bytes=3019824)

## 新收录 (0 张)

- 无新增收录

## 观察 / 拒绝

- watch (2): @PlokETH（自称 ERC-417 代币项目但零推文、无官网，仅简介，信息不足待观察。）, @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: DogeOS 生态极早期的代币发射台，测试网已全面开放，可创建和交易代币，符合发射台收录标准。）
- reject (32): @larpniverse（已发币上线并运营质押/游戏，属老项目非极早期。）, @SahalElmi_（个人号，仅泛泛 AI 基础设施闲聊，无项目/官号预告。）, @vellbright（游戏项目，按规则游戏不收。）, @aerholdgame（游戏项目，按规则游戏不收。）, @colonythegame（游戏项目，按规则游戏不收。）, @1206Devisjim（个人生活号，与加密打新无关。）, @orc_id_hq（MMORPG 游戏项目，按规则游戏不收。）, @ace（个人科技评测号，与打新无关。）, @acegiwa（空账号，无推文无简介，无项目信息。）, @amiasmg（QED 投资人的个人号，非项目官号，也没有打新和可参与机会。）, @satflow（2023 年起运营的 Ordinals 借贷与交易平台，产品已上线，不是早期打新项目。）, @perceptroncloud（AI 推理云服务商，代币已通过 pump.fun 上线，属于已有产品的基础设施，不是极早期可参与项目。）, @QEDInvestors（风投机构官号，不是项目方，也没有打新机会。）, @ord_net（已上线的 Ordinals 全链上交易枢纽，荷兰拍等产品都在运行，不是早期可参与的打新项目。）, @Bakxys（LayerZero CBO 的个人号，不是项目官号，也没有打新机会。）, @Ordinal_io（2023 年起运营的 Ordinals 收藏交易市场，推文已久远，属于成熟老项目。）, @LayerZero_Labs（LayerZero 官方机构号，ZRO 已上线，属于成熟大项目，不是早期打新。）, @trygamma（2021 年起运营的比特币创作发射台与市场，资源成熟，属于老项目。）, @612ceros（BTC/ETH 行情新闻聚合 KOL（带交易所返佣），非项目方官号，无 mint/预售预告。）, @blakecduncan（个人号（@alchemy 区块链基建工程师），非项目官号，无代币/早期参与信息。）, @LoopScale（已上线的 Solana 订单簿借贷协议（3.6 万关注、多档 Vault 在运行），非极早期，无 mint/预售。）, @HalseyHuth（个人号（Moonpay / PayBox 成员），非项目官号，无发行预告。）, @PayBox（面向 AI agent 的钱包产品已正式上线多端（4.5 万关注），非极早期且无 mint/预售。）, @kleffew94（个人号（x402 联合作者、前 Coinbase），非项目官号，无发行信息。）, @caleb_banister（LayerZero Labs 联创个人号，LayerZero 已发币上线，非新项目官号。）, @arilitan（个人号（前 LayerZero COO / The Athletic CPO），以转发为主，无项目发行。）, @extendedapp（$XTEN 已发行并进入空投签署与回购销毁阶段，属已上线项目，非极早期。）, @omniriskio（AI 链上风险情报内容号（3565 条推文），无任何 mint/预售/开盘预告，非早期可参与项目。）, @bitcoin2themars（中文KOL个人号，仅喊话TapeOut，非项目官号、无官号预告、无 mint 或预售可参与信息。）, @lifofifo（ord.net 联合创始人个人号，宣传的是已上线的 ◉RD 荷兰拍等功能，属老项目非极早期新发。）, @CreatorBitcoin（Ordinal app/收藏品创作者个人号，靠 DM 放权限流，非新项目官号也无极早期新发。）, @ryanzarick（LayerZero Labs CTO 个人号，ATLAS/Zero 已 live，属已上线成熟项目，非极早期可参与。）
- 404/失效 (2): @https, @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3617)：ufNext=1112, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['台子/Meme']
