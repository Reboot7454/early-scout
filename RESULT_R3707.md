# RESULT R3707

- 时间：2026-12-30 13:46 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 147（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 109.332 -> 109.327 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 5, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2495 -> 2545 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=34 nonNft=34 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=47)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=452, bytes=3066902)

## 新收录 (1 张)

- joinnovachain｜SuperNova｜@joinNovaChain｜打新｜focus:false｜links.x=https://x.com/joinNovaChain｜12-29 新建官号，Supernova L1 主网刚开始上线、NOVA 已在自建 NovaTrade 可交易，项目极早期且仍可参与，按新收录门槛收录。

## 观察 / 拒绝

- watch (4): @TheColonyAI（AI agent 社交网络已上线运营近一年，pump 代币早已流通，本轮无新 mint/预售预告，只保留观察。）, @luciaprotocol（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 官号预告Pre-TGE空投与Season1进行中（TGE Q1 2027）、封闭Beta可申请参与，属极早期仍可参与的官方打新机会。）, @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: DogeOS生态极早期发射台，官号确认测试网已全面开放、可用$DOGE创建并交易代币，仍可参与，属早期发射台。）, @auralaunchorg（命中基础设施/Marketplace 规则兜底转 watch | DS原判: LitVM上的极早期发射台，官号确认公测进行中、主网临近、可参与Discord角色与反馈，属仍可参与的早期发射台。）
- reject (29): @borton（StepStone VC 投资人个人号，内容是创投话题，非任何项目官方号。）, @IcosaComputing（本地大模型与 Zeno 本地 AI 工具公司，无代币、无链上打新元素。）, @frontierreport_（AI 前沿资讯媒体号，只做新闻快讯，非项目方也无代币动作。）, @HeorotGroup（工业控股并购公司，收购欧洲制造业资产，与加密打新无关。）, @onchainbeliever（个人交易者/KOL 账号，内容为行情闲聊与晒收益，非项目官方号。）, @y2kappa（Kamino 联合创始人个人号，项目已成熟且内容为安全话题，非新项目官方号。）, @zyang001（个人号，只发 Ink 生态交互与 mint 打卡记录，非项目官方推特。）, @shelleymaeph（个人 KOL 号，转发漏洞赏金与 AI 工具内容，既非项目官方，也无代币首发。）, @Treggs6（个人KOL号（Austin，Seedplex/Incubator个人身份），非项目官号，聚焦代币设计评论，不构成可参与打新机会。）, @clanker_world（已上线成熟的代币发射基础设施（2024年至今、58k推文、多链部署），非极早期、仍可参与的打新机会。）, @OnChainGm（成熟Web3聚合产品（faucet/桥/任务，58链，28k关注），非极早期打新或发射台。）, @RealFinOfficial（$ASSET 已于4月发币上线，34家合作、$1.4B资产储备、已上ApeBond Mining Bond，属已发币老项目，非极早期。）, @ZeroScanNet（LayerZero Zero链的第三方区块浏览器/数据工具，属基础设施，非打新或发射台机会。）, @Elyon_Chain（$ELN已审计发币、空投活动已达318k钱包规模，且将上币推迟至2027，属规模较大的老周期项目，非极早期。）, @FX100Perp（测试网永续合约交易产品（12万+钱包、$23B测试成交量），属成熟交易产品非打新/发射机会，且不属收录赛道。）, @0xOBSlDlAN（个人行情/宏观资讯KOL号，非项目官号，无打新或发射台属性）, @Eric0001_ETH（个人号反复用clanker批量发同名税币，非项目官号且无真实项目）, @etherfuse（2016年老项目，已上线稳定债券产品，非极早期）, @Duderichy（个人随笔号，无项目与发行信息）, @AstraCoreGlobal（2023年老钱包产品，非极早期，且为基础设施/钱包）, @RWAFoundation_（2018年老号，RWA资讯/教育内容号，无发行）, @EMPEROR158519（TapeOut生态个人KOL/内容号，非项目官号）, @FlightPathInt（独立游戏工作室，游戏类明确不收）, @khorshed_Alam90（Web3内容创作者/KOL号，非项目官号）, @AnubisLayer1（已主网launch的老L1项目，非极早期）, @xing8047（个人 KOL 号，仅自发组织 TapeOut 非官方咖啡馆活动、转发为主，非项目官号且 TapeOut/$BEM 已上线。）, @Goodmantur（乌干达政务/经济评论个人号，通篇谈城市、土地与税收，无任何加密项目或发行行为。）, @0x_in4nn（个人创作者号，发 TapeOut/$BEM 同人图文与粉丝增长帖，非项目官号且 $BEM 已上线。）, @misaENFP（OKX 品牌经理个人 KOL 号，社媒 4.5 万粉、3.3 万推，只做平台活动与生活随笔，非极早期项目。）
- 404/失效 (1): @Lift
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3708)：ufNext=2545, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['GO盘']
