# RESULT R3704

- 时间：2026-12-30 12:16 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 140（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 109.377 -> 109.369 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 3, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2345 -> 2395 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=55 nonNft=53 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=40)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=453, bytes=3067667)

## 新收录 (2 张)

- playmintxyz｜PlayMint｜@PlayMintXYZ｜台子/Meme｜focus:false｜links.x=https://x.com/PlayMintXYZ｜极早期 Solana 游戏发射平台官号，fwing=6、tw=111，已发币并持续预告平台上线，Discord alpha-1 捕获
- ps3padsol｜PS3Pad｜@PS3PadSol｜台子/Meme｜focus:false｜links.x=https://x.com/PS3PadSol｜极早期Solana发射台，官号刚公布官方CA并已开盘，仍可参与

## 观察 / 拒绝

- watch (3): @caissonone（命中基础设施/Marketplace 规则兜底转 watch | DS原判: X Layer 上极早期代币发射台官号，tw=9、fwing=3，官号已确认代币发射并持续建设，Discord alpha-1 捕获）, @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: DogeOS上极早期发射台，测试网开放可参与，官号持续预告）, @auralaunchorg（命中基础设施/Marketplace 规则兜底转 watch | DS原判: LitVM上极早期发射台，官号预告主网临近且公开beta进行中）
- reject (29): @Vmaxpax（地缘政治/国防评论个人号，无任何加密项目或打新预告）, @Vensan123（NFT 收藏者个人号，仅讨论 AKCB，无自有项目或打新预告）, @DailyProfilerCo（期货交易培训/教育账号，非加密打新项目）, @PippinwareLLC（游戏开发工具/游戏公司，属游戏与基础设施，按规则不收）, @INKpawnFi（Ink 上 NFT 借贷协议，已上线运营并已发币，属老项目/基础设施，非极早期打新）, @yydsbubble（中文 KOL/个人号，仅点评他人项目，非项目官方号）, @Jasonwuloveai（AI/机器人个人开发者号，无加密项目或打新预告）, @maxpopedog（教皇宠物狗 meme 粉丝号，无项目官方定位或打新预告）, @Treggs6（个人号，讨论代币经济与Launch to Seed观点，非项目官号）, @UmbraPrivacy（已上线运行的隐私协议，非极早期新项目）, @amiasmg（QED投资人个人号，非项目官号）, @OnChainGm（已上线多链faucet/任务平台，非极早期新项目）, @RealFinOfficial（已发币$ASSET并上线测试网的老项目，非极早期）, @luciaprotocol（已发币$LCI并启动空投，非极早期）, @QEDInvestors（风投机构官号，非打新项目）, @cryptozone1013（DeFi教育KOL号，非项目官号）, @Bakxys（LayerZero Labs高管个人号，非项目官号）, @Elyon_Chain（已发币$ELN并上线DEX，且官方将上市推迟至2027，属已上线老项目）, @LayerZero_Labs（LayerZero Labs官方机构号，非极早期打新项目）, @FX100Perp（永续合约交易平台，已运行20周测试网，属基础设施非打新）, @blakecduncan（个人号，Alchemy工程师，非项目官号）, @LoopScale（已上线借贷协议，运行多年，非极早期项目）, @0xOBSlDlAN（个人KOL号，发布行情宏观资讯，非项目官号）, @HalseyHuth（个人号，Moonpay/Paybox员工，非项目官号）, @PayBox（已上线产品，AI代理钱包，非极早期打新项目）, @kleffew94（个人大V号（x402 合著者、前 Coinbase），非项目官号，无任何 mint/预售/白名单/空投入口，不构成极早期可参与打新。）, @caleb_banister（LayerZero Labs 联合创始人个人号，LayerZero 早已发币上线，非极早期项目且无参与入口。）, @arilitan（前 LayerZero Labs COO 个人号，仅少量生活/投资推文，无项目官号属性与打新入口。）, @omniriskio（AI 加密风险情报/鲸鱼异动分析号，仅有观点内容，无 mint、预售、测试网或空投等可参与入口。）
- 404/失效 (2): @giwa, @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3705)：ufNext=2395, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['打新']
