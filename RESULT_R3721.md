# RESULT R3721

- 时间：2026-12-30 20:46 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 143（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 109.125 -> 109.125 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 3, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 78 -> 128 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=49 nonNft=46 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=43)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=452, bytes=3070028)

## 新收录 (9 张)

- usequadrabot｜Quadra Bot｜@usequadrabot｜台子/Meme｜focus:false｜links.x=https://x.com/usequadrabot｜Base 上 @ 提及即发币的发射台 Bot 官号，产品刚上线并接入 Hydra 榜单，仍可继续发币参与。
- launchonfable｜Fable｜@launchonfable_｜台子/Meme｜focus:false｜links.x=https://x.com/launchonfable_｜极早期官号（tw=5、fwing=0）发布自有产品预告，仍可参与，符合官号预告收录。
- freerai｜Freerai｜@Freerai_｜打新｜focus:false｜links.x=https://x.com/Freerai_｜官号确认 $FREER 于 1 月 4 日在 techfun 上线，仍可参与，属极早期首发。
- decayrebase｜decay!｜@decayrebase｜台子/Meme｜focus:false｜links.x=https://x.com/decayrebase｜极早期发射台，官号发布上线与机制说明，仍可参与。
- pantherion-coin｜Pantherion｜@Pantherion_coin｜打新｜focus:false｜links.x=https://x.com/Pantherion_coin｜官号确认 1 月 5 日正式上线并开放 NFT 卡登记，仍可参与，属极早期首发。
- toiletpadfun｜Toilet Pad｜@Toiletpadfun｜台子/Meme｜focus:false｜links.x=https://x.com/Toiletpadfun｜极早期 Base 发射台，官号发布上线与代币信息，仍可参与。
- fyrepadfun｜FYREPAD｜@fyrepadfun｜台子/Meme｜focus:false｜links.x=https://x.com/fyrepadfun｜极早期 Solana 发射台，官号发布产品介绍与参与入口，仍可参与。
- useintera｜Intera｜@Useintera｜台子/Meme｜focus:false｜links.x=https://x.com/Useintera｜极早期 AI 代理兑换层，官号发布产品介绍，仍可参与。
- chatonsolx｜SolChat｜@ChatOnSolx｜打新｜focus:false｜links.x=https://x.com/ChatOnSolx｜官号 12-29 刚建、仅 5 条推文、21 关注，属极早期；官号自己发预告说 SolChat 即将上线，并邀请大家在开门前锁定参与，符合「官号确认、极早期、仍可参与」两条。

## 观察 / 拒绝

- watch (5): @caissonone（命中基础设施/Marketplace 规则兜底转 watch | DS原判: X Layer 上极早期 Uniswap v4 发射台官号（仅 15 推），平台可创建并交易代币，仍可参与。）, @HumanBehindArt（极早期艺术项目官号，但 0 条推文没有预告或时间，先列入观察。）, @luciaprotocol（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 预 TGE（Q1 2027）项目官号，Season 1 空投与封闭内测仍可参与，属打新候选。）, @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: DogeOS 上极早期代币发射台官号，测试网已全面开放可创建/交易代币，仍可参与。）, @auralaunchorg（命中基础设施/Marketplace 规则兜底转 watch | DS原判: LitVM 上极早期发射台，官号称主网临近并开放公测，仍可参与。）
- reject (20): @CryptoHood55（个人 KOL 喊单号，反复贴同一 Solana 代币 CA，无项目官网、无官号预告，不属项目官方推特。）, @jconorgrogan（个人研究评论号，内容为 Polymarket 内幕交易与比特币史考据，无任何项目/代币动作。）, @Qromerolauro（个人创始人号，仅在推文提到自己在做的 agent 工具，无独立项目官号、无官网与任何 mint/上线预告。）, @Jeetius（交易带单 KOL，推文为 Pump.fun 代币喊单与收益晒图，非项目官方推特。）, @INKpawnFi（$PAWN 已发币流通、借贷与质押已正式运行，属已上线 DeFi 借贷协议，非极早期打新。）, @bloodclientapp（Solana RPC 客户端基础设施项目，短期只有黑客松预告，无代币、无 mint/预售可参与。）, @MrCampbell（Ink Foundation CMO 个人号，Ink 为成熟链且仅口头提 Q1 TGE，无项目官号预告与具体参与入口。）, @bugmithresearch（安全研究/漏洞赏金内容号，发布免费方法论清单，无代币、无项目 mint 动作。）, @Gabyyweb3（AI/链上数据资讯分析 KOL，只做观点与报告解读，无自有项目官号或预告。）, @Yhubee__（KOL/大使推广号，近期推文为 Parimatch 博彩赞助内容，非项目官方推特。）, @leftclickbuynft（资深 NFT 艺术家个人号，日常与艺术观点为主，无任何打新或发射台预告。）, @Treggs6（个人创始人号阐述 Launch to Seed 观点，非项目官号且无具体可参与入口。）, @OnChainGm（多链水龙头+跨链桥聚合工具，属基础设施且无发射预告，非打新标的。）, @miningunivers3（矿圈媒体/KOL 信息号，只做第三方挖矿项目测评，非项目官号。）, @newgodev（安全研究员个人号，发布开源审计/渲染工具，非项目官号且无打新预告。）, @zksecurityXYZ（安全审计与研究机构，属基础设施服务，非打新项目。）, @0xTugg（个人号，讨论 pair.fund 与机器人，非项目官号。）, @0xOBSlDlAN（个人号都是加密资讯与宏观日报式内容，没有任何代币、mint 或可参与的打新预告，属于 KOL 或资讯号，不收。）, @syntral_（AI agent 目录产品已上线运行，属应用或工具类基础设施，无代币或 mint 计划，不属打新范围。）, @ZeroScanNet（这是 LayerZero「Zero」链的第三方社区区块浏览器或数据工具，属于基础设施；没有代币发行或打新入口，故不收录。）
- 404/失效 (2): @TokyoAfterglow_, @DivoraAgent
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3722)：ufNext=128, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['台子/Meme']
