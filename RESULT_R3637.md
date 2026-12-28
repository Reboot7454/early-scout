# RESULT R3637

- 时间：2026-12-29 01:16 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 150（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 111.129 -> 111.125 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2112 -> 2162 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=34 nonNft=33 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=50)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=444, bytes=3045993)

## 新收录 (0 张)

- 无新增收录

## 观察 / 拒绝

- watch (1): @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: DogeOS 生态极早期发射台，官号活跃发布 testnet 开放与发射功能，仍可参与。）
- reject (33): @heyrobinsi（项目已上线并已发币（$HeyRobin 有 CA、staking 已 live），属已上线项目而非极早期可参与打新。）, @JackyGekko（个人 KOL/交易者账号，内容为 NFT 与代币评论，非项目官号。）, @valhist（个人 KOL/社区成员账号，仅预告个人项目，非可参与打新官号。）, @albusxyz（个人社区建设者账号，内容为个人动态与 DAO 介绍，非项目官号。）, @jravise332（极低关注个人号，内容零散无项目定位，非官号。）, @Jookiaus（个人号，内容为数据交易人脉群，非加密打新项目官号。）, @BerkeleyRL（AI 研究机构账号，非加密打新项目，无代币/发射。）, @ganjathang（个人号，内容为个人观点与 @perpupfun 开发，非项目官号；perp 类亦硬排除。）, @Lotion_joe（个人 KOL 账号，内容为行情评论，非项目官号。）, @Bandit_IRL（个人号，内容为对 @dphnAI 等已上线代币的评论，非项目官号。）, @satrush（已发币上线并运行多季挖矿活动，属已上线老项目，非极早期。）, @Oringold_（个人 KOL 号，仅发 CAS20 科普与 meme 角度，非项目官号。）, @CyreneAI（已上线多项目发射的平台，非极早期，且非 Elysium 生态。）, @HODLonAnubis（$HODL 已上线并上 CoinGecko，属已发币老项目。）, @ethnimbus（以太坊客户端基础设施团队，非打新项目。）, @AstraCoreGlobal（已运营的钱包/DEX 产品，非极早期发射项目。）, @ApexTradeFund（传统期货 prop firm 促销号，非加密打新项目。）, @Anubis_Labs（AnubisChain 生态孵化器/资本机构，非极早期发射项目。）, @Rocket_Swap_（已运营的 DEX 产品，非极早期发射项目。）, @solquicks（Solana 生态 KOL/个人号，无自有打新项目，仅转发与日常互动）, @ignatevdev（个人开发者号，时间线为空，无项目官号与打新信息）, @nachollanillo（Web3 营销个人号，仅评论行业话题，无自有项目）, @milkbeard5（个人号，讨论既有代币 $MMRUSH 机制，非极早期新项目）, @satoshi_owl（个人号，几乎全为转推，仅一条 Solflare 推广，无自有项目）, @phoenixfunding（期货 prop firm 商业号，非加密打新项目）, @_itzsammy（个人政治/社会评论号，与加密打新无关）, @TapeAfeng（TapeOut 生态 KOL/布道者个人号，非项目官号）, @maksimmoon（DogeOS 生态个人号，游戏 DOGE MOON 已上线，非极早期打新）, @xeriscoin（钱包项目已主网上线并完成迁移，属老项目非极早期）, @pluto3003（个人KOL/持仓布道号，长期为既有 $BTTY、BRC-20唱多并点评Etchy，非新项目官号且无可参与的极早期发射。）, @EMPEROR158519（TapeOut 社区成员/内容号，自提案构思（TapeWiki Quest、Chipet）与生态宣传，非项目官号，无新发射可参与。）, @tenitoka_eth（个人研究/分析号，聚焦 LayerZero/ZKsync/Starknet/Cronos 的解锁与销毁数据解读，非项目官号，无早发可参与。）, @Leandro99613768（个人社区成员，为既有 $DOG 社区做复古小游戏，属游戏/个人号，非项目官号且无新发可参与。）
- 404/失效 (4): @https, @vect_fun, @GFFutures, @The
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3638)：ufNext=2162, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['GO盘']
