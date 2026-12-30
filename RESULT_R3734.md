# RESULT R3734

- 时间：2026-12-31 03:32 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 139（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 108.926 -> 108.919 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 1, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 728 -> 778 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=57 nonNft=53 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=39)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=435, bytes=3048116)

## 新收录 (3 张)

- ink-duet｜Ink Duet｜@Ink_duet｜打新｜focus:false｜links.x=https://x.com/Ink_duet｜极早期官号(tw=3,fwing=1)有独立官网，官号发布Ink链游戏免费mint活动(300个Clacks NFT，5小时窗口)
- tomykite｜GARU Studio｜@tomykite｜打新｜focus:false｜links.x=https://x.com/tomykite｜GARU NFT创作者平台官号，发布Early Access与waitlist预告，仍可参与
- in-brc｜inBRC｜@in_BRC｜台子/Meme｜focus:false｜links.x=https://x.com/in_BRC｜官号宣布 inBRC launchpad 上线，Fractal 铭文可 1:1 映射为 BNBChain 可交易代币，属极早期发射台且仍可参与。

## 观察 / 拒绝

- watch (4): @Treggs6（个人号，讨论 Launch to Seed 模式与项目观点，非项目官号，无自身可参与打新动作。）, @caissonone（命中基础设施/Marketplace 规则兜底转 watch | DS原判: X Layer 上极早期发射台，官号宣布平台演进与股票交易对上线，仍处早期可参与阶段。）, @Qubit_protocol（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 项目官方推特，12-26 新创建、粉丝仅 14 的极早期后量子 L1，公测网开放运行节点并可每 24h 领 1000 测试 QBT，仍可参与且未发币。）, @0xTugg（创始人个人号，提及在 pair.fund 上构建含 GIWA_by_Upbit、LitecoinVM 的基础设施，但尚无 mint/白名单等具体参与方式。）
- reject (27): @arminbuilds（个人号，内容为OpenAI/Grove工作与投资随笔，无项目打新预告）, @dadson_smart0（内容写手/开发者个人号，发Layer2科普与早安帖，无项目预告）, @bol3x_art（像素画NFT创作者个人号，接单作品集，非项目官号）, @Shinemoore1（社区CM/Mod个人号，转发他人项目mint信息，非项目官号）, @gpixelsfam（NFT社区Mod个人号，仅LFG与转发，无项目预告）, @albertbogoraz（个人号，发NFT giveaway与交易感想，非项目官号）, @123_capital（做市商/量化机构官号，发订单簿研究报告，非打新项目）, @ehsan_3（ZIG Finance生态增长个人号，发zEMS代币已上线内容，非极早期新项目）, @alloco_fi（ETFT 平台已正式上线并开放 mint，属已上线产品而非极早期未开盘项目。）, @HumanBehindArt（官号零推文，无任何预告或可参与动作，无法确认项目状态。）, @luciaprotocol（已发 $LCI 并启动 Season 1 空投与预 TGE 活动，属已发币项目，非极早期。）, @ocelot_fi（杠杆代币平台已上线多市场并持续上新资产，属已上线产品，非极早期打新。）, @amiasmg（QED Investors 合伙人个人号，属投资机构个人号，非项目官号。）, @deloraprotocol（跨链桥/API 基础设施已上线并持续集成合作方，属基础设施且已上线，不收。）, @QEDInvestors（风投机构官号，发布行业报告与观点，非打新项目。）, @Bakxys（LayerZero CBO 的个人号，不是项目官号；且 LayerZero/ATLAS 已是成熟已发币项目。）, @axxel_ai（AI 量化交易产品已全面上线并收费（返佣链接），没有发币、测试网或早期参与窗口。）, @LayerZero_Labs（LayerZero 老项目官方号，ZRO 早已发币上线，非极早期新打新标的。）, @blakecduncan（Alchemy 工程师的个人技术号，不是项目官号，无打新或早期参与内容。）, @LoopScale（Solana 链上借贷/金库产品已成熟运行，仅常规资产上线与暂停公告，无早期参与窗口。）, @HalseyHuth（PayBox/MoonPay 成员的个人号，属于个人投资者视角内容，不是项目官号。）, @PayBox（AI Agent 钱包产品已在 iOS/Android/桌面全面上线并有 4.5 万粉丝，无发币或早期参与线索，不属极早期。）, @newgodev（个人 Web3 安全研究员账号，只开源个人工具，不涉及项目打新。）, @kleffew94（x402 合著者的个人号，只发观点与转推，不是项目官号。）, @caleb_banister（LayerZero 联合创始人个人号，仅零星调侃转发，无新项目预告与可参与窗口，项目已成熟上线。）, @arilitan（Ari Litan 个人号（前 LayerZero COO），仅转推和玩笑内容，无任何项目官号预告与可参与信息。）, @zksecurityXYZ（ZKP/MPC/FHE 安全审计服务商，发布审计与研究内容（VLean），非代币发射或可参与打新项目。）
- 404/失效 (2): @https, @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3735)：ufNext=778, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['打新']
