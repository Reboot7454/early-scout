# RESULT R2989

- 时间：2026-12-15 09:25 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 145（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 4、五核心栏 KW 5、Mentions 3 + 候选复核 58）
- GetXAPI: balance_total 20.968 -> 20.774 | spendUsdEst≈0.1430
- smartFollow: {"calls": 18, "newHits": 2, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 882 -> 932 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": false, "DogeEVM": false, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": false, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=52 nonNft=46 | keywordSentToDs=19 | nonKwSentToDs=10 (probed=61)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=9 | dsFallback=false
- docsSynced: true (candidates=374, bytes=2817953)

## 新收录 (5 张)

- worldtraderh｜Worldtrade｜@worldtradeRH｜打新｜focus:false｜links.x=https://x.com/worldtradeRH｜Robinhood Chain 上链上股票永续交易所，官号活跃发布产品视频与预告，仍处早期可参与
- copylefted-eth｜copylefted｜@copylefted_eth｜打新｜focus:false｜links.x=https://x.com/copylefted_eth｜官号发布neuralady链上mint项目，极早期且仍可参与
- makermindsol｜MakerMind｜@MakerMindSol｜打新｜focus:false｜links.x=https://x.com/MakerMindSol｜Solana上MIND代币的AI做市swarm项目，官号极早期且已发币可参与
- perpsfun｜PerpsFun｜@PerpsFun_｜台子/Meme｜focus:false｜links.x=https://x.com/PerpsFun_｜12-11 新创建的 Solana 发射台+永续合约平台，上线仅 3 天、仍有大量新币可参与发射，属极早期台子。
- pepevoyagers｜Pepe Voyagers｜@PepeVoyagers｜打新｜focus:false｜links.x=https://x.com/PepeVoyagers｜极早期官号（tw=4、fwing=4），官号明确公布 12-15 14:30 UTC 免费 mint 及申请入口，仍可参与。

## 观察 / 拒绝

- watch (2): @claylabsinc（官号发游戏/建模视频预热，但定位为游戏创作平台，非明确打新项目）, @TollyLabs（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 官号 12-10 发布 Bitcoin RGB 原生发射台 Tollypad，12-14 已上线 signet 并可参与测试，属极早期发射台。）
- reject (22): @AliHamza3389（个人KOL号，主要发meme币喊单与持仓，非项目官号）, @realfi_co（已上线稳定币产品并有3.2M市值，属老项目非极早期）, @Oliver6768（个人CEO号，AI产品非加密打新项目）, @0xhimark（个人号，发milady图片与闲聊，非项目官号）, @uncsnipes（个人KOL号，发meme币喊单与CTO，非项目官号）, @Jun__Yoo（个人研究员号，发AI/加密研究文章，非项目官号）, @bitflow（Stacks 头部 DEX，2022 年上线运营成熟，本轮无新打新事件。）, @Poqum_wallet（后量子 Bitcoin 钱包已上线主网与 Testnet4，属已交付基础设施，无可参与的 mint/发射窗口。）, @QasedNetwork（12-12 官号确认 $QSD 已发币上线并建池交易（mint/freeze 已撤销），早期发行窗口已过。）, @GraniteBTC（2023 年起的 Bitcoin 借贷老项目，积分计划已运行，非极早期。）, @Stillslats（Base 上代币化股票借贷应用已运营并有真实用户，无发币或早期参与窗口。）, @pantheonvaults（已上线 90+ Creator Index Vault 的成熟平台，代币已流通，非极早期。）, @NoosProtocol（NOOS 代币已上线并运行销毁/释放机制，ACN 网络已运行，属成熟项目无新打新窗口。）, @VelarBTC（2023 年起老项目，2026 年初 PerpDEX 遭攻击，近期无任何新发行动作。）, @one_bns（Stacks 上老牌 BNS 域名项目，2023 年已上线，非极早期新打新。）, @ArkadikoFinance（2021 年上线的 Stacks 稳定币协议，老项目。）, @stx（已更名 Tenero 的 Stacks 交易工具老号，非极早期。）, @robertjfclarke（个人号，非项目官号。）, @unlostmoney（资金找回服务，非打新/发射台项目。）, @epayelysium（$EPAY 已在 Oxley 完成拍卖并上线交易，已发币上线。）, @perptools（DEXTools 旗下永续 DEX，老项目且已上线 LayerZero Atlas。）, @0xifreqs（链上研究/Alpha KOL 号，非项目官号。）
- 404/失效 (1): @rober
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R2990)：ufNext=932, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['打新']
