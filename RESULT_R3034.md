# RESULT R3034

- 时间：2026-12-16 08:30 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 141（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 150.465 -> 153.636 | spendUsdEst≈0.1390
- smartFollow: {"calls": 18, "newHits": 284, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 15 -> 65 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=72 nonNft=66 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=45)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=405, bytes=2855724)

## 新收录 (5 张)

- catsevmnft｜Cats EVM｜@catsEVMnft｜打新｜focus:false｜links.x=https://x.com/catsEVMnft｜极早期官号（tw=3、fwing=10）发布免费mint预告并开放GTD申请，符合收录。
- annumfi｜Annum｜@AnnumFi｜打新｜focus:false｜links.x=https://x.com/AnnumFi｜极早期官号（tw=19、fwing=0）发布Soon on @ponsdotfamily预告视频，Robinhood Chain固定利率协议，符合收录。
- tavexamini｜TAVEXA MINI｜@TAVEXAMINI｜挖矿｜focus:false｜links.x=https://x.com/TAVEXAMINI｜极早期 Telegram 挖矿 mini app 官号，Genesis Era 活跃（796 矿工），仍可直接参与挖 TVX
- fairstartdotfun｜FairStart｜@fairstartdotfun｜台子/Meme｜focus:false｜links.x=https://x.com/fairstartdotfun｜全新 Solana 公平发射台官号，主网程序刚上线（12-16），仍在极早期可参与
- paws-pad｜PawsPad｜@paws_pad｜台子/Meme｜focus:false｜links.x=https://x.com/paws_pad｜创建仅 1 天的 Solana AI 宠物发射台官号，$PAWS 配对已开、仍可创建/参与

## 观察 / 拒绝

- watch (5): @BloomFallxyz（有官网与gacha/$GROVE机制，但官号0推文、无任何预告，暂列观察。）, @dropcastXYZ（Elysium生态极早期项目，但官号仅1条推文且无明确预告/参与入口，暂列观察。）, @shrincsbook（BTC上AI agent社交平台，官号活跃但无明确mint/参与预告，暂列观察。）, @outrun_market（官号有官网但 6 条全是转推、无任何官号原创预告，暂列观察，下轮重新判断）, @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 项目官方号：PAWUP 是 DogeOS 背书的可编程代币发射台，当前在 Chikyū 测试网阶段，官号称即将上线，属极早期且仍可参与。）
- reject (24): @Brainbox_34（个人KOL/增长教学号，无项目或打新预告，非项目官号。）, @Thelegend0288（个人号，内容为meme比赛与白名单转售，非项目官号。）, @kordaxdegen（个人degen号，内容为喊单$TWO，非项目官号。）, @mim_coin_sol（$MIM已在Pumpfun发币上线，属已发币老项目，不收。）, @picadura__（个人投资者号，转推为主，非项目官号。）, @LayerZero_Labs（ZRO 早已上线发币，本号只是公司主体回购公告，非极早期打新）, @realfi_co（RealFi 稳定币/收益产品已上线且代币运行（市值 320 万美元），非极早期新盘）, @influencebyYe（个人 KOL 号（2013 年创建），发的是 GIWA/测试网推荐链接，非项目官号）, @plether_fi（美元指数永续 DEX 主网已上线并结束审计，属成熟交易产品，无打新/预售事件）, @crypto_ninjas（新闻/研究媒体号（5.7 万关注、7.6 万推文），只做行业资讯解读，非项目官号）, @TapeAfeng（个人号，Tapeout 生态布道/KOL 内容，非项目官方或可参与发行）, @caleb_banister（该号是 LayerZero 联合创始人的个人号，不是项目官方账号，也没有新项目或打新预告。）, @marrnueldev（个人开发者账号，仅自述自建 CadaCaso 项目进展，非项目官号。）, @hellotradeapp（产品已上线的链上券商 App，有真实交易和 1.2 万关注，非极早期打新项目。）, @arilitan（该号是 LayerZero 前高管的个人号，不是项目官方账号，也没有打新信息。）, @ereborbank（这是美国持牌商业银行的官方账号，银行已运营，资产超 80 亿美元，非加密打新项目。）, @OrecastNews（澳交所矿业公司新闻资讯账号，AI 辅助报道，非加密项目。）, @rialto_xyz（该号是 Robinhood Chain 上已上线运营的股票代币交易平台，有 11 月成交量数据，非极早期。）, @QuantumCats（2023 年的比特币 Ordinals NFT 合集，已在二级市场流通，属老项目。）, @amiasmg（该号是 QED Investors 合伙人的个人号，不是项目官方账号，近期无加密打新动态。）, @Bitcoin_Punks_（2023 年就已铭刻完成的 10k 铭文 PFP 老项目，早已全部 mint 并上二级市场，不属于极早期仍可参与的打新）, @QEDInvestors（老牌 fintech 风险投资机构官号，讨论行业报告与投资组合，非可参与的极早期加密打新项目）, @bitcoinshroom（2024 年已发行的比特币铭文像素蘑菇合集，属老 NFT 项目，无新 mint 或极早期参与入口）, @Bakxys（LayerZero Labs CBO 的个人账号，转推为主，不是独立项目官号，无打新可参与活动）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3035)：ufNext=65, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['打新']
