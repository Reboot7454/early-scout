# RESULT R3730

- 时间：2026-12-31 01:16 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 143（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 108.965 -> 108.965 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 2, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 528 -> 578 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=67 nonNft=64 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=43)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=443, bytes=3059140)

## 新收录 (3 张)

- quorumchamber｜Quorum Chamber｜@quorumchamber｜打新｜focus:false｜links.x=https://x.com/quorumchamber｜官号极早期（fwing 15）且自述 $QRM 在 Solana 上把 GLM-5.2 切成 19,200 个 seat，官网与 demo 已上线，仍可参与。
- realstraycat｜stray cat｜@realstraycat_｜台子/Meme｜focus:false｜links.x=https://x.com/realstraycat_｜官号极早期（fwing 1、tw 18），自述 1:1 free mint 给 @0xstraysnft 持有者，官号已发 free mint 预告并已 sold out，符合极早期官号预告收录。
- opportunitydefi｜Opportunity｜@OpportunityDeFi｜打新｜focus:false｜links.x=https://x.com/OpportunityDeFi｜链上期权协议官号，产品刚上线并开放 Preseason 大使申请与积分，官号自述、仍可参与，符合两条新门槛。

## 观察 / 拒绝

- watch (5): @Chain0xs（个人 KOL 号，虽预告 Litecoin meta 与 launchpad，但非项目官号，按规则个人号不收。）, @caissonone（命中基础设施/Marketplace 规则兜底转 watch | DS原判: X Layer 上基于 Uniswap v4 的极早期发射台，官号新建且创作者仍可参与发币。）, @HumanBehindArt（极早期官号有独立官网但零推文无任何预告，无参与入口，暂列观察。）, @luciaprotocol（命中基础设施/Marketplace 规则兜底转 watch | DS原判: Pre-TGE 空投季仍在进行、代币未发，官号可参与，按打新收录。）, @Qubit_protocol（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 抗量子 L1 极早期官号（tw=15、fol=9），公共测试网、网页钱包、自动水龙头、TS SDK 均已上线，可跑节点/领测试币，仍可参与。）
- reject (26): @apoorveth（个人开发者号，内容为以太坊钱包 UX 与 EIP 讨论，非打新项目官号。）, @atomictessellat（传统材料/矿业公司官号，无加密打新或 mint 内容。）, @johnhenderson（Airtree VC 合伙人个人号，内容为 AI 产品评论，非打新项目。）, @Mzhr_XBT（行情 KOL 个人号，内容为 TA 与市场评论，非项目官号。）, @saxenasaheb（Base 生态个人 KOL 号，内容为观点与社区评论，非项目官号。）, @ehsan_3（ZIGFinance 生态增长个人号，内容为 zEMS 与倒计时，非新项目官号。）, @vikdevs（West Kite 创始人个人号，内容为产品日常，非打新项目官号。）, @Quotrons404（Ink 链 ERC-404 已铸造并持续二级成交，属已上线老项目，无新开盘可参与。）, @Treggs6（个人 KOL 号，推广 Launch to Seed 生态，非项目官号，不收录。）, @alloco_fi（ETFT 已于 12-30 正式上线 BNB Chain 并开放铸造，非极早期，无新开盘可打。）, @ocelot_fi（杠杆代币产品已上线运行，当前仅新增标的，非极早期且无新发行可打。）, @amiasmg（QED Investors 合伙人个人 VC 号，非项目官号，无打新信息。）, @rCOMSDEP（加纳现实责任合作社采矿公益计划，与加密打新无关。）, @deloraprotocol（跨链资金 API 已成熟上线并集成多家 dApp，属基础设施，非极早期打新。）, @QEDInvestors（老牌 fintech 风投机构内容号，只发行业评论与 IPO 报告，无任何代币/发射或可参与机会。）, @Bakxys（LayerZero Labs CBO 个人号，所述 ATLAS 已正式上线，非新发射或可参与的极早期机会。）, @LayerZero_Labs（LayerZero Labs 官号仅 2 条推文，内容为自购 ZRO 的财务公告，ZRO 已上市，非新打新机会。）, @axxel_ai（AI 量化交易终端已正式上线并反复推 10% 返佣链接，属已运营产品，无 mint/预售或早期额度。）, @blakecduncan（Alchemy 工程师个人号，讨论 EIP-8141/智能账户等技术观点，非项目官号、无发射。）, @LoopScale（Solana 订单簿借贷协议，已上线运营两年余（3.6 万粉），属成熟项目，本轮无新发射或早期机会。）, @HalseyHuth（PayBox/MoonPay 从业者个人号，多为 AI/agent 观点转评，非项目官号，无发射动作。）, @PayBox（AI Agent 钱包已全平台上线（iOS/Android/桌面/Web，4.5 万粉），属成熟运营产品，无 mint/预售/钟点。）, @newgodev（个人安全研究员账号，仅分享开源工具与日常，无项目发行或可参与打新，属个人号不收。）, @kleffew94（个人工程师/KOL 账号，讨论 AI 与 agent 界面观点，无项目官方发行或参与入口。）, @caleb_banister（LayerZero 联合创始人个人号，老项目已发币，无新项目或早期参与入口。）, @arilitan（LayerZero 前 COO 个人号，现为个人生活简介，无项目发行或早期参与入口。）
- 404/失效 (1): @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3731)：ufNext=578, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['挖矿']
