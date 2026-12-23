# RESULT R3404

- 时间：2026-12-24 01:58 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 139（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 115.746 -> 115.742 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 2, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2930 -> 2980 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=90 nonNft=88 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=39)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=392, bytes=2933326)

## 新收录 (6 张)

- ciborro｜1000 Agents onchain｜@ciborro｜打新｜focus:false｜links.x=https://x.com/ciborro｜官号自宣「1000 agents onchain」免费 mint，时间为12月28日、ETH链，无钟点但极早期仍可参与，按新门槛收录。
- solrocketpad｜SolRocket｜@SolRocketPad｜台子/Meme｜focus:false｜links.x=https://x.com/SolRocketPad｜Solana发射台官号亲自宣布下个上线项目Bunker(PQC)，称预售与白名单详情即将公布，仍可参与
- flipithq｜Flipit｜@flipithq｜台子/Meme｜focus:false｜links.x=https://x.com/flipithq｜LitVM 原生发射台官号，极早期小号(fol 36/fwing 5)、仍可自由部署代币参与，符合发射台收录门槛。
- zpadsol｜Zpad｜@ZpadSol_｜台子/Meme｜focus:false｜links.x=https://x.com/ZpadSol_｜Solana⇄Zcash 发射台/终端官号，账号极新(fol 402/fwing 3)、发射台仍在持续更新且可参与部署，按发射台门槛收录。
- ascensiononhl｜Ascension｜@AscensionOnHL｜Elysium 生态｜focus:false｜links.x=https://x.com/AscensionOnHL｜极早期官号（tw=32/粉52/fwing=2，2025-10 建号），官号已开放 waitlist 并称即将在 Elysium 上线，符合“官号+极早期+仍可参与”，无需先有钟点。
- retrahub｜Retra｜@retrahub｜Elysium 生态｜focus:false｜links.x=https://x.com/retrahub｜极早期官号（2026-12-17 建号，tw=18/粉55/fwing=7），官号已明确宣布在 Elysium 部署并预告独立 $RETRA 新代币合约，仍可参与。

## 观察 / 拒绝

- watch (4): @jyatrofsky（艺术家个人号，KiSS 版画已出到 #9/#25 属持续发售，非极早期首发；KiSSletoe 假期开放中仍可参与。）, @moonwalker408（11月中发 #Extracted0nes「COMING SOON + EARLY BIRD WL」，此后40天无项目进展，近期为社区互动，无法确认仍可参与。）, @AntiHerdtrader（仅1条原创推文，自称全合一台交易App上架审核中并给出 Solana 官方代币CA，无法确认是否仍处早期首发。）, @InferaPad（创建3天的 Solana AI推理网络官号，已上线6个链上研究工具，但未见代币发行/预售/参与入口的官号预告。）
- reject (24): @bystevenr（个人交易KOL，仅行情复盘与交易收益分享，非项目官号，无打新标的。）, @yashhsm（个人创始人号（suzitrade），推文为产品方法论与AI/创投随笔，无mint/预售信息。）, @itsmepris0ner（Alpha喊单KOL，推文均为推荐 @WiredonInk 等他人项目，非项目官号。）, @pilldotdev（0推文、16粉的AI agent 基础设施账号，无代币/mint/预售预告，非打新标的。）, @snappai_（a16z SR 体育赛事模拟预测应用，无代币/mint/预售，属应用工具而非打新标的。）, @DAMM_Capital（量化DeFi资管机构，已上线多年并在Morpho等运行，无新mint/预售，非极早期打新）, @amiasmg（QED投资人个人号，VC合伙人发言，非项目官号亦非打新）, @ZKGraph（bio已带pump.fun合约地址且产品已live上线，属已发币上线项目，按门槛不收）, @dailydotxyz（实验艺术NFT平台老项目（2023创建、15k粉），Eggs为NFT艺术mint非加密打新）, @nadoHQ（Kraken团队在Ink链上的成熟perp/现货交易所，已上线运营，非极早期打新）, @QEDInvestors（全球fintech风投机构官号，纯行业报告/投后内容，非项目方亦非打新）, @Testnetly（测试网/空投指南聚合工具号，属内容目录非项目方本身，不建新卡）, @Peplord（PulseChain/HEX社区KOL内容号（经营PulseTickers），非项目方且无打新/mint）, @tydroHQ（Ink链Aave系借贷协议，规模已达$1B TVL并接入Kraken Pro，成熟运营非打新）, @DenariaFinance（Arbitrum 上已上线长期运营的 perp DEX，无新币或早期参与窗口，不属极早期打新。）, @Bakxys（LayerZero Labs CBO 的个人号，属个人账号且主体已是大项目。）, @CrusherHODL（PulseChain 个人分析号、KOL，无项目官号或新发售行为。）, @LayerZero_Labs（LayerZero 主体官号，已发币(ZRO)成熟大项目，非极早期打新。）, @dr_pegger（PulseChain 个人宏观/链上分析 KOL，非项目官号，无打新动作。）, @stitchdegen（个人 Meme 研究/喊单 KOL，非项目官号，无官方 mint 行为。）, @VexicanHexican（Hexican/PulseChain 社区个人号，内容为站队喊单，非项目官号。）, @InkNameService（Ink 链上 .ink 域名基础设施，已上线运行一周，无新币/新 mint 型打新窗口。）, @blakecduncan（Alchemy 员工个人号，内容为智能账户/后量子技术随笔，无独立项目、无 mint 或预售动作。）, @DeFiTriggs（PulseChain 老生态 KOL 号，原创仅 4 条、大量转推，无新项目或可参与机会。）
- 404/失效 (1): @https
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3405)：ufNext=2980, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['打新']
