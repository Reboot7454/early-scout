# RESULT R3320

- 时间：2026-12-22 07:31 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 90（SmartFollow 17、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 0、五核心栏 KW 2、Mentions 1 + 候选复核 52）
- GetXAPI: balance_total 119.918 -> 119.824 | spendUsdEst≈0.0880
- smartFollow: {"calls": 17, "newHits": 4, "errors": 1}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1847 -> 1897 (kept=50)
- laneReads: {"LayerZero": false, "Tape/电路": false, "GIWA": false, "DogeEVM": false, "BTC": false, "Starknet": false, "kwCore_打新": false, "kwCore_挖矿": false, "kwCore_台子/Meme": false, "kwCore_CAS20": false, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=22 nonNft=22 | keywordSentToDs=16 | nonKwSentToDs=10 (probed=40)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: flash(thinking=True) empty/unparsed (finish=stop) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=6 | dsFallback=false
- docsSynced: true (candidates=355, bytes=2878384)

## 新收录 (0 张)

- 无新增收录

## 观察 / 拒绝

- watch (0): 无
- reject (26): @hyperagentapp（AI 员工/营销代理 SaaS 产品，非加密打新项目，无代币或 mint 线索。）, @capydotai（AI 编码代理产品，免费模型推广，非加密打新项目。）, @Gathi32（NFT 收藏者个人号，仅转推与收藏讨论，非项目官号。）, @girlnamednisa（个人生活号，内容为日常吐槽，与加密打新无关。）, @CaptainChiotte（纯转推个人号，无原创内容与项目线索。）, @r_a_b_z（Pixelateids NFT 创作者个人号，项目已上线二级市场，非极早期打新。）, @eliasmufa（VC 投资人个人号，讨论 AI 与投资，非项目官号。）, @Vechki（Web3/AI 内容创作者个人号，转发推广与教程，非项目官号。）, @BlackRockBase_（仿冒 BlackRock 名义的 Base 链 meme 代币，已发币上线，非极早期可参与。）, @orbie_robot（开源家用机器人硬件项目，非加密打新，仅提及 peaq 数据网络。）, @LayerZero_Labs（LayerZero 官号已发币上线（ZRO），属于成熟老项目，且没有新的 mint 或预售可参与。）, @caleb_banister（这是 LayerZero 联合创始人的个人号，主要发日常短评，不是项目官号，也没有打新动作。）, @arilitan（这是前 LayerZero COO 的个人号，几乎全部是转推，没有项目官方预告，也没有打新动作。）, @amiasmg（这是 QED Ventures 合伙人的个人号，发的是 fintech 投资观点，不是项目官号，也没有打新。）, @QEDInvestors（这是 fintech VC 机构号，发布行业报告和活动预告，不是项目官号，也没有可参与打新。）, @Bakxys（这是 LayerZero CBO 的个人号，宣传的 ATLAS 已正式上线，没有新的可参与打新。）, @blakecduncan（这是 Alchemy 员工的个人号，讨论以太坊基础设施和模型对比，不是项目官号，也没有打新。）, @LoopScale（Loopscale 是已上线运行的 Solana 借贷协议，有真实 TVL 和金库，不属于极早期可参与打新。）, @HalseyHuth（这是 Moonpay、PayBox 成员的个人号，主要发 AI 工具和生态动态，不是项目官号，也没有预售预告。）, @PayBox（PayBox 已在 iOS、Android 和 Web 全面上线，拥有 4.5 万关注，属于成熟产品方，未见发币或预 mint 信号。）, @omniriskio（AI 链上风险情报分析产品，推文全是行情/鲸鱼行为科普，无代币首发、mint 或可参与白名单，属已上线运营的数据工具。）, @ryanzarick（LayerZero 联创兼 CTO 个人号，谈 ZRO/ATLAS/Zero 主网与后量子签名，ZRO 已上线，非新项目打新。）, @SteakhouseFi（成熟 DeFi 金库策划机构，产品已上线并接入 Morpho/Base 等，属老项目运营公告，无 mint 或早期参与。）, @reservoir_xyz（金库策略产品 Agua 已上线 4 个月、TVL 超 20M，属已运营收益产品，非早期打新。）, @energy_0x（个人创意/AI 内容创作者号，推文为视频剪辑与互动转发，非项目官方号，无任何代币发行。）, @cryptomedics01（Web3 增长/KOL 个人号，内容是社区成长心得与行情吐槽，属个人号，不收录。）
- 404/失效 (1): @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3321)：ufNext=1897, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['挖矿']
