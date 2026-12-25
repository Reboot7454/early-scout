# RESULT R3492

- 时间：2026-12-26 00:45 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 139（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 114.435 -> 114.431 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1096 -> 1146 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=46 nonNft=44 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=39)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=413, bytes=2983538)

## 新收录 (2 张)

- donordotcharity｜donor.charity｜@donordotcharity｜台子/Meme｜focus:false｜links.x=https://x.com/donordotcharity｜Flap 上的「慈善发射台」Charity Pad，官号建号仅3周、上线约12小时即募得2万美元并接入 GMGN 标记，极早期且仍可参与，按台子收录。
- world-of-stark｜World Of Stark｜@world_of_stark｜打新｜focus:false｜links.x=https://x.com/world_of_stark｜官方推特极早期，只有 1 条推文和 1 个关注；官方公告宣布测试网开放试玩，并可免费领取首套卡组，仍可立即参与

## 观察 / 拒绝

- watch (3): @orxyne（建号仅1天、2条推文的极早期多链 token 索引 API 与 MCP 服务器，纯基础设施且免费，无代币或开盘安排；Elysium 仅为支持链之一，无具体部署公告。）, @Zibitechfun（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 建号仅1天、5条推文的极早期 Solana 后量子安全项目，有独立官网并已在官号公布代币合约，属仍可参与的早期代币首发。）, @redactpad（极早期隐私代币发射台账号，但账号 0 推文、官号未发任何预告，无法确认可参与，先列观察）
- reject (29): @Super_Guyue（BNB 返佣/带单 KOL 个人号，推文是自身推广、邀请码与抽奖，非项目官号。）, @rootnepp（NFT 抽奖/GTD 名额二道贩子，代他人项目（Qsharkworld、CrazyMines_）发 giveaway，非项目官号。）, @1XNEXORIAN（仅 16 粉、0 推文、简介自挂 rootnepp 创始人，属配合抽奖的小号，无项目与官网。）, @jcspinell（CollabFund 普通合伙人个人 VC 号，只做实投观点评论，无项目发行。）, @RyanMWexler（SignalFire 企业级 VC 个人号，内容为 AI 投资评论，非项目官号。）, @arpanpunyani（Garuda VC 合伙人个人号，只官宣已投项目融资，非发行方官号。）, @christine_tsai（500 Global CEO 个人号，生活与观点为主，非项目官方推特。）, @AtomusVentures（投资机构号但 0 推文、39 粉，无任何项目或发行线索。）, @avhidotsol（已融资上线产品 ordr 的联合创始人个人号，属个人号且非极早期打新。）, @noy_cos（个人 Meme 喊单号，反复推同一 pump 合约（MERS-Cov），非项目官号。）, @grokmetaverse（假称「5天后上线币安/Coinbase/一线CEX」的0.01预售价盘，CEX说法前后乱改、堆砌数十个cashtag，典型高危资金盘。）, @PoolzPad（已发币并成熟运营的IDO平台（$POOLZ 已在 Robinhood Chain 上线），非极早期新项目，当前只有 $MISFIT 公开销售在跑。）, @amiasmg（QED Investors 合伙人个人号，发帖为个人观点与所投金融科技公司点评，无新项目或打新动作。）, @deadpouule（Ink 上的发射台 Hookit 已正式上线并已发行 $INKAT 等代币，属已开盘台子的创始人个人号，非极早期新项目。）, @QEDInvestors（fintech 风险投资机构官号，内容为行业报告与所投公司宣传，无任何极早期打新项目。）, @Bakxys（LayerZero Labs CBO 个人号，内容为已上线产品 ATLAS 与 $ZRO 相关宣传，属老项目个人号。）, @LayerZero_Labs（LayerZero Labs 官方号，但在说的是从二级市场增持已上线 $ZRO，属成熟项目公告，不属极早期打新。）, @clanker_world（已是成熟代币发行平台，日更周榜和生态内容，非极早期、无新 mint 可参与）, @Hannah_juzi（个人 Meme 与美股行情 KOL 账号，非项目官号，内容为市场评论，无打新预告）, @blakecduncan（Alchemy 区块链基础设施工程师个人号，仅技术讨论，无打新或预售预告）, @LoopScale（Solana 上已上线成熟借贷协议，目前内容为金库收益和风控公告，非极早期打新）, @HalseyHuth（PayBox 和 MoonPay 团队成员的个人号，发行业技术评论，非项目官号，无打新预告）, @PayBox（AI 代理钱包产品已上线，支持 iOS、Android、桌面和 Web，属成熟基础设施，无 mint 或预售）, @kleffew94（x402 白皮书合著者的个人号，内容为技术观点与工具评测，非项目官号，无打新预告）, @caleb_banister（LayerZero Labs 联合创始人的个人号，LayerZero 早已上线，无新发行或打新动作）, @arilitan（个人号（前 LayerZero COO），近期无任何打新预告或官号项目动态，非项目官号。）, @AnubisLayer1（Anubis Chain 主网已上线（4 月起，2.8 亿笔交易），属已发币上线老项目，非极早期打新。）, @omniriskio（AI 加密风险数据/情报分析产品，推文均为行情观点文案，无代币发射或参与方式。）, @J72MeDia（足球集锦剪辑媒体号，内容与加密/打新完全无关。）
- 404/失效 (1): @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3493)：ufNext=1146, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['GO盘']
