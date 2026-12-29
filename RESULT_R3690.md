# RESULT R3690

- 时间：2026-12-30 05:16 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 141（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 109.596 -> 109.59 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 2, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1645 -> 1695 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=50 nonNft=48 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=41)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=stop) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=4 | dsFallback=false
- docsSynced: true (candidates=451, bytes=3064484)

## 新收录 (0 张)

- 无新增收录

## 观察 / 拒绝

- watch (1): @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: DogeOS上极早期发射台官号，测试网已开放、可参与创建与交易代币，官号持续发布预告与进展。）
- reject (33): @frontierreport_（AI 前沿资讯号，仅 1 条推文报道谷歌 Gemini 泄露，无任何代币/mint/预售预告，非打新项目官号）, @poiThePoi（个人生活/吐槽号，求职 SRE/SWE，内容与加密打新完全无关）, @BiaLos（NFT 艺术家/项目方个人号，内容为已上线合集的感想与交易评论，非新项目官号也无未开盘 mint）, @AmbitiousTuu（个人 NFT 玩家号，主要转发抽奖并参与他人项目 Waitlist/Seed 申请，非项目官号）, @Ox_pms（名为 Pms protocol 但内容为代其他项目发 GTD/FCFS 抽奖的 KOL 号，未发布自身 mint/预售预告）, @bsentrylauncher（官号已宣告「We are live」并公布合约、空投已发完，属已发币上线项目，非可参与的极早期）, @Nishat20907456（空投/抽奖 KOL 个人号，推文全是替他人项目做 GTD 抽奖，非项目官号）, @JosephineOriak_（个人 memecoin 交易与内容创作者号，只评论他人 mint，无自有项目官号或发行预告）, @SireChaussette（Pokecatch 网页宝可梦同人游戏作者，属于游戏/非加密项目，按规则不收）, @letsbuildmore（个人评论号，只发社会/哲学/AI 行业观点，无任何项目或代币信息）, @Treggs6（个人号，讨论代币经济与Launch to Seed观点，非项目官号且无自身可参与打新。）, @amiasmg（QED投资人个人号，仅转推与观点，无项目官号或打新预告。）, @OnChainGm（已上线多链工具/水龙头聚合平台，非极早期新项目，属基础设施。）, @MiningWithVijay（挖矿推广/返佣KOL号，非项目官号，内容为多项目推广。）, @luciaprotocol（已发币$LCI并开启Season1空投与Pre-TGE，属已上线老项目，非极早期。）, @SlateAgent（$SLATE已在Elysium通过Montra上线交易，属已发币上线项目，非极早期。）, @QEDInvestors（老牌VC机构号，内容为行业观点与报告，非打新项目官号。）, @Bakxys（LayerZero Labs CBO个人号，非项目官号，无打新预告。）, @WolverinuRH（已发币上线（有CA）并运营游戏与发射台，属已上线老项目，非极早期。）, @LayerZero_Labs（LayerZero 官方号，项目已发币上线，推文仅披露自购 ZRO 的财务信息，不是极早期打新项目）, @blakecduncan（Alchemy 员工个人技术号，内容为以太坊/智能账户讨论，无任何项目发射信息）, @LoopScale（Loopscale 已是成熟借贷协议，推文全是既有金库与收益率运营内容，非极早期项目）, @HalseyHuth（Moonpay/PayBox 成员个人号，转发 x402、AI 工具观点，无早期项目参与入口）, @PayBox（PayBox 已上线 iOS/Android/Web 并有 4.5 万关注，属成熟产品而非极早期可参与打新项目）, @kleffew94（个人投资人/KOL 号，内容为 AI agent 交互观点，无项目官网或发射线索）, @caleb_banister（LayerZero 联合创始人个人号，发帖随意无项目预告，不属可参与早期机会）, @arilitan（前 LayerZero COO 个人号，仅 2 条原创且长期不活跃，无任何早期项目线索）, @omniriskio（AI 加密风险情报媒体型账号，最近原创停留在 6 月且全部为行情感悟，无任何发射或参与机制）, @ZeroScanNet（Zero 链社区区块浏览器，属基础设施类工具号，账号很新但无任何代币发射或参与入口）, @agora_（个人日语生活吐槽号，与加密打新无关。）, @dogdamassa（已发币的老项目社区号，非极早期新项目。）, @ianai_lab（$DOG 内容/行情分析 KOL 号，非项目官号。）, @TangoTango（个人 $DOG 信仰者号，仅转推，无项目官号属性。）
- 404/失效 (1): @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3691)：ufNext=1695, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['挖矿']
