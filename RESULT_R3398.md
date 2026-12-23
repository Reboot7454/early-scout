# RESULT R3398

- 时间：2026-12-23 22:43 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 140（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 115.86 -> 115.853 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 2, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2630 -> 2680 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=88 nonNft=86 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=41)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=379, bytes=2913591)

## 新收录 (3 张)

- zecpadx｜ZecPad｜@zecpadX｜台子/Meme｜focus:false｜links.x=https://x.com/zecpadX｜极早期官方发射台账号，已上线原生 ZEC 领取与支付页，仍可参与，属新台子收录范围。
- pizzaovens｜Pizza｜@Pizzaovens｜台子/Meme｜focus:false｜links.x=https://x.com/Pizzaovens｜Base 上当日上线的 $PIZZA 项目官号，32 粉极早期，烤箱竞价与费用回购机制仍在运行，可参与。
- layer2ethio｜Layer 2 Ethereum (L2E)｜@layer2ethio｜打新｜focus:false｜links.x=https://x.com/layer2ethio｜官号自2026-12-06起仅5条原创，公布ETH区块在Solana验证、SOL跨链带证明回家等主网里程碑，属官方极早期仍在推进、可跟进参与的项目。

## 观察 / 拒绝

- watch (2): @rybinfx（Slava Rybin 的生成视觉/WebGL 创作者账号，12-13 称「更新时间下周公布」，但至今未见代币、mint、白名单或名额信息，且主体是个人艺术家，先列观察。）, @thesis_markets（项目官号极早期（10 粉、零推文），但没有任何预告或可参与入口，先列 watch，后续重判。）
- reject (29): @AzzleAI（Base 上代币已在交易并单小时 +670%，官号在发行情公告与「预言机暂停更新」，属已发币上线项目，不满足极早期仍可参与。）, @0xMartinGbz（个人账号（martingbz.eth，前 Aave/ACI），主要在评论 Ink 生态与 Kraken 借贷，不是项目官号也没有任何早期发行预告。）, @MrCampbell（Ink 基金会 CMO 的个人号，内容是招聘 builders 与生态调侃，没有代币或早期参与入口。）, @0xsubugatai（Kraken/Payward 链上负责人的个人号，内容为 Ink 借贷上线、Meme 与防骗提示，不是可参与的新项目。）, @MisturWolf（Kraken 链上业务负责人的个人号，以理念长文为主，无任何代币发行、mint 或早期参与信息。）, @WhaleFinance（纯「JUST IN」行情与宏观快讯刷屏号，无产品、无代币、无参与方式，属新闻聚合搬运。）, @SupremeJacket33（113 粉的小号，内容为交易心态与哲思碎念，无项目实体、无代币与参与方式。）, @bizzxbt（仅 9 条推文的自述型「frontrunner」个人号，最新一条只写「time to dream again」，无项目实体与发行线索。）, @strollerno（「No Strollers」反婴儿车/早教理念倡导运动账号，纯社会学与非加密内容，与打新无关。）, @amiasmg（QED 投资人个人号，非项目官号，无打新线索。）, @boidsemerge（AI 群体智能研究账号，仅发论文实验推文，无代币或打新活动。）, @ZKGraph（代币与跨链桥已上线、供应已锁仓，属已发币项目，非极早期新盘。）, @coinage_media（老牌社区媒体号，已发 $COINAGE，非新项目发射。）, @shifdotfun（$SHIF 与 DN404 NFT 已上线并流通，属已发币项目，非极早期打新。）, @QEDInvestors（VC 机构账号，发布行业研究，非打新项目官号。）, @Alpaca_Swap（ALPACA 代币与质押已上线流通，属已发币项目，按规则不收。）, @Testnetly（测试网聚合与指南站，属工具媒体，非新项目或发射活动。）, @Peplord（PulseChain 行情/数据 KOL 号，非项目官号或打新线索。）, @Bakxys（LayerZero CBO 个人号，非项目官号，且 LayerZero 已成熟上线。）, @CrusherHODL（PulseChain 个人分析师/KOL 号，非项目官方账号。）, @LayerZero_Labs（LayerZero 官方企业号，但项目成熟、ZRO 已上线，基础设施非极早期。）, @dr_pegger（PulseChain 宏观/生态个人 KOL 号，非项目官方账号。）, @VexicanHexican（HEX/PulseChain 个人社区号，在争辩与转发，非项目官方账号。）, @blakecduncan（Alchemy 区块链基础设施工程师个人号，非项目官方账号。）, @UseEachXyz（零推文、无简介、无官网，无任何项目信息，无法判断。）, @DeFiTriggs（PulseChain 个人 KOL 号，只转推与喊单，非项目官方账号。）, @yourfriendSOMMI（个人行情KOL号，仅发山寨季/BTC观点并导流YouTube与Telegram，无项目方预告与可参与打新动作。）, @poohmoneyHQ（$POOH 为2023年4月 stealth launch 的老meme币，合约已公开三年，属已发币上线老项目。）, @LoopScale（Solana 订单簿借贷协议，产品与多链金库已长期运行（含事故暂停与恢复公告），属已上线老项目，无新打新动作。）
- 404/失效 (3): @TryMandates, @DarwinLabsX, @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3399)：ufNext=2680, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['Elysium']
