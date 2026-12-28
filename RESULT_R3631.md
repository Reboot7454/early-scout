# RESULT R3631

- 时间：2026-12-28 22:16 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 143（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 111.425 -> 111.407 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 3, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": ["Casheep CAS-20 (@CASHEEP_CAS20) · 23:00 CST"]}
- ufCursor: 1812 -> 1862 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=30 nonNft=29 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=43)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=439, bytes=3039395)

## 新收录 (2 张)

- casheep-cas20｜Casheep CAS-20｜@CASHEEP_CAS20｜打新｜focus:false｜links.x=https://x.com/CASHEEP_CAS20｜官号确认首个CAS-20 NFT系列12-28 23:00 CST公平mint，极早期仍可参与。
- trycerebr｜Cerebr｜@tryCerebr｜Tape/电路｜focus:false｜links.x=https://x.com/tryCerebr｜TapeOut 生态构建奖二等奖项目，官号仅 52 粉/13 推极早期，定位为链上神经电路，官网与合约细节清晰。

## 观察 / 拒绝

- watch (2): @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: DogeOS链上模块化代币发行平台，测试网已全面开放，官号极早期仍可参与。）, @Phos_Xphere（Xphere 首个混合发射台，12-28 官号发 Something New Is Coming 预告，但自身代币已上线并持续回购/质押，非新打新标的且无具体时段。）
- reject (30): @tradbengal（个人交易KOL，仅讨论已上线meme币行情，无项目官号预告）, @63pasta（个人号，仅评论RingsSOL等已上线项目，无官号预告）, @zackory（个人号，仅发短链与情绪内容，无项目定位或预告）, @GaonaEliza55939（$BSIDE已上线Ethereum并公布合约，属已发币项目，非极早期）, @HumanBehindArt（0推文、无任何预告或参与信息，仅Discord捕获）, @ianzinn081（个人NFT/体育博彩KOL，仅推广他人项目，非项目官号）, @CrazyMines_（P2E游戏项目，按规则游戏类不收）, @scexofficial（越南持牌交易所，已运营成熟平台，非极早期打新）, @theGeekyMidget（音乐/科技创业者个人号，与加密打新无关）, @QuanpegArt（$QPEG已开放Ethereum交易并公布合约，属已发币项目）, @miningunivers3（移动挖矿项目测评/资讯KOL号，非项目官方，无自身打新或发行。）, @Oringold_（MEME/CAS20叙事解读KOL个人号，仅提供角度不发行资产，非项目官方。）, @HODLonAnubis（$HODL已在oftfun上线并登上CoinGecko，非极早期、已发币上线。）, @BruceBlue（个人KOL/投资人账号，发布TapeOut研报与随笔，本身不是打新项目。）, @ethnimbus（老牌以太坊共识客户端基础设施团队，无代币发行与打新窗口。）, @phi_token（Pi生态挖矿应用已获主网徽章、逾万用户，非极早期新项目。）, @AstraCoreGlobal（Anubis生态钱包基础设施，已成型，无自身代币首发或打新动作。）, @Anubis_Labs（AnubisChain生态孵化器官方号，发布品牌与声明内容，无非交易打新入口。）, @Rocket_Swap_（Anubis 生态已上线 DEX，推文全为社区互动问答，无 mint/预售预告，非极早期打新。）, @xaxtrading（XAX Vault 已运作半年并发放 XEF 奖励，属已上线收益金库，非极早期打新。）, @CronosNetwork（Cronos 公链官方号（1.2 万粉），仅升级浏览器/烧币提案进展，属老项目官方渠道。）, @Being_DerpyAF（2021 年起的成熟 Meme 文化品牌/内容号，近推为情绪陪伴文案，无发行或参与窗口。）, @_itzsammy（个人账号，内容为社会政治评论，与加密打新无关，属个人号不收。）, @maksimmoon（个人开发者账号（DOGE MOON 游戏作者），非项目官号，且游戏已上线 testnet。）, @zakk_okx（OKX 高管/官号矩阵账号，发布 X Layer 抗量子激励规划，非独立早期项目。）, @pluto3003（Ordinals/BRC-20 个人 KOL 号，主要发研究长文与行情观点，无项目发行。）, @EMPEROR158519（个人KOL/社区创作者，发TapeOut创意帖与同人短视频，非项目官号、无mint或参与入口，不予收录。）, @tenitoka_eth（分析师个人号，长文解读LayerZero/Starknet/Cronos解锁与销毁数据，非项目官号、无打新事件。）, @Leandro99613768（$DOG社群成员个人号，自称在做一个复古小游戏，非项目官号且$DOG系已上线老项目。）, @xing8047（中文个人KOL，内容为对meme风气与行情的吐槽，非项目官号、无任何可参与入口。）
- 404/失效 (2): @https, @The
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3632)：ufNext=1862, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['台子/Meme']
