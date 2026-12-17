# RESULT R3112

- 时间：2026-12-17 23:29 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 143（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 2、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 139.018 -> 138.859 | spendUsdEst≈0.1410
- smartFollow: {"calls": 18, "newHits": 1, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 798 -> 848 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=122 nonNft=108 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=48)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=431, bytes=2923577)

## 新收录 (2 张)

- blockrisetech｜Blockrise｜@BlockRiseTech｜台子/Meme｜focus:false｜links.x=https://x.com/BlockRiseTech｜极早期Bitcoin Runes发射台(11-22建号)，V4主网合约已部署，官号发布操作流程仍可参与
- launchonrlz｜Realize｜@LaunchOnRLZ｜台子/Meme｜focus:false｜links.x=https://x.com/LaunchOnRLZ｜官号自述 no token live、仍在开放 partner launch 招募，属极早期可参与且无钟点不影响收录。

## 观察 / 拒绝

- watch (5): @axusdao（AXUS DAO 是社区/alpha 合作号，自身没有 mint 或代币，推文只是替合作项目（Tosheez、Hoodmallard 等）发 whitelist；这些项目并非它自己发行，先列 watch。）, @proteustrade（新建项目官方账号（有官网 proteus.trade、简介“The quiet side of Solana”），符合极早期项目官方账号的特征，但推文为 0 条，没有任何自家预告，暂时无法判断是否可参与，先列 watch 观察。）, @QwaddlePad（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 极早期官号(12-06建号)已确认Genesis免费mint与公售钟点，WL与测试网仍可参与）, @swarmiumio（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 极早期Elysium生态项目(12-08建号)，官号开源SDK并上线可交互dapp，已进Elysium hackathon，仍可参与）, @Hansaonelysium（空壳号：建号(12-11)后无简介、无推文、无官网，无法确认项目内容与参与方式，暂列观察）
- reject (27): @DROPALPHAA（有 1499 条推文，但全部是转推，没有任何原创内容，也不是项目自己的官方号，属于纯转发信息聚合账号。）, @RiolaAdri58499（个人中文账号，推文只有 3 条，内容是“希望新号不要被封了”这类个人动态，不是项目官方号。）, @ReemarhRee（个人 NFT 收藏者和 KOL 账号，日常发“今日 mint 清单”和钱包资格查询，不是项目官号，且提到的项目多数已经进行或已经 mint。）, @coinanalyst（账号有 0 条推文，没有官网和项目定位，只有 16 个关注，属于没有内容的空壳号。）, @PiterMOOON（SKYNET 代币已经在 Jupiter 验证并上线交易，属于已发币项目；该账号是持有者或宣传号，不是极早期仍可参与的项目。）, @babble_by_bryan（个人账号，关注只有 1，推文 0 条，简介是 operator/investor/poet，与打新项目无关。）, @igaincurrency（个人交易者账号，带有 fomo.family 推荐返佣链接，推文是 Solana/Elysium 交易吐槽与自负盈亏复盘，没有项目发行或官方账号属性。）, @DmiCota_（个人 AI 和营销内容创作者，推文讲创业与 AI 工具，与任何代币发行或打新无关。）, @whalynxyz（新号0推文无任何公告，业务为链上分析工具属基础设施，无打新或可参与事件）, @perptools（DEXTools旗下perp DEX，已上线运营并有积分赛季，属已上线perp DEX非极早期打新）, @crypto_ninjas（加密新闻媒体号，仅做资讯与CAS20等标准科普解读，非项目官号且无打新事件）, @robtmb1（个人主播KOL在pumpfun喊单推广$CHILDREN/$Bear等meme币，币已发CA开盘，非项目官号）, @extendedapp（已发币($XTEN)且运营中的perp DEX，含回购与质押，属老项目非极早期打新）, @Bcrypto00（个人KOL号在pumpfun直播推广CATEMAS等meme币，代币已发CA上线，非极早期项目官号）, @BoomBotsOnSui（$BOOM 已发币且主打游戏与 Sui Trenches 指数内容，非极早期可参与打新。）, @faceofsol（个人/KOL 账号（7.2 万推、个人 bio），项目官号应为 @mihaopfps，非项目官方推特。）, @0rxbt（个人自述 building @aixbt_agent 的开发者号，且 20 条全为转推、无任何官方预告。）, @pacifica_fi（永续合约平台已在 Arbitrum 上线交易并有满档活动，属已上线老项目。）, @Dog_Planet_ERC（2021 年老号，多链代币 DPC/DPS/DP 已在流通并做挖矿玩法，非极早期。）, @OndoPerps（Ondo 旗下美股永续产品已上线交易并进入 Season 2，属已上线成熟项目。）, @dYdX（成熟治理型衍生品协议官网官号，仅发治理与合约规则通知，非打新。）, @dumbnamenumbers（Genius 前 CEO 的以太坊个人研究账号，项目本体为 @0xFacet，非项目官号。）, @edgeX_exchange（5 万粉成熟 perp DEX，已发 $EDGE 并做空投与补贴活动，非极早期。）, @fiveoutofnine（这是个人开发者账号，推文内容只是马拉松、驾照和怀旧数字等日常，没有任何项目官方预告或可参与的发行。）, @tradeparagon（该产品已在 Hyperliquid 上线运行，是永续和幂次合约平台，没有代币预售、mint 或白名单等早期参与入口，不属于极早期打新。）, @punk4464（这是 2018 年注册的个人账号，最新原创停在 5 月且为观点闲聊，没有项目官方预告，也没有 mint 或白名单入口。）, @popdex_（该平台是已运营三个月的永续 DEX（$120M+ 持仓、$1B 峰值日量），仅通过交易赛和返佣拉新，没有代币首发或白名单窗口。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3113)：ufNext=848, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['GO盘']
