# RESULT R3340

- 时间：2026-12-22 17:31 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 114（SmartFollow 17、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 3、五核心栏 KW 2、Mentions 4 + 候选复核 60）
- GetXAPI: balance_total 118.186 -> 118.052 | spendUsdEst≈0.1120
- smartFollow: {"calls": 17, "newHits": 3, "errors": 1}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2847 -> 2897 (kept=50)
- laneReads: {"LayerZero": false, "Tape/电路": false, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": false, "kwCore_打新": true, "kwCore_挖矿": false, "kwCore_台子/Meme": false, "kwCore_CAS20": true, "kwCore_GO盘": false, "kwCore_Elysium": false}
- keywordPromoted=28 nonNft=27 | keywordSentToDs=20 | nonKwSentToDs=10 (probed=45)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 | dsFallback=false
- docsSynced: true (candidates=353, bytes=2870595)

## 新收录 (3 张)

- noderadotfun｜Nodera｜@noderadotfun｜台子/Meme｜focus:false｜links.x=https://x.com/noderadotfun｜极早期Robinhood Chain发射台官号，tw=2/fwing=5，已公布发行即交易与手续费分润机制
- mutationcodeapp｜Mutation｜@Mutationcodeapp｜打新｜focus:false｜links.x=https://x.com/Mutationcodeapp｜Discord alpha-1 捕获的极早期链上实验项目，tw=0 但有独立官网与清晰项目定位
- tumisworld｜Tumi｜@TumisWorld｜台子/Meme｜focus:false｜links.x=https://x.com/TumisWorld｜官号仅1推「Hello world」、fwing=1，有独立官网与定位且被 Discord alpha-1 捕获，极早期仍可参与

## 观察 / 拒绝

- watch (3): @qshift_ink（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 极早期Ink链发射台官号，tw=2/fwing=5，已发coming soon预告视频，仍可参与）, @mancomeme（原创极少(1/16)、仅一句无关日文，无任何发射/白名单/soon预告，项目定位不明，先列观察）, @xlayer（该账号没有简介、没有官网，也没有任何推文，官方推特资料全空；它仅由 WatchLink 线索带入，无法确认项目定位与参与方式，因此列为观察，不建卡。）
- reject (24): @heypcbai（AI硬件/PCB设计平台，非加密打新项目，已有338推、8078粉丝不算极早期）, @hk4788（个人/KOL号，关注3530远大于粉丝102，无官网无项目定位，时间线无原创公告）, @moto_the_shadow（Base上$MOTO NFT免费mint已于12-21全部售罄(2000/2000)并进入reveal，不再可参与）, @banthropicz（$BANTHROPIC 代币已于12-21在Solana上线并登上Dexscreener，属已发币上线）, @hie_crypto（日本个人meme交易KOL号，讨论$総行情，非项目官号、无自家发行）, @LayerZero_Labs（LayerZero 官方主体账号，ZRO 早已上线流通，属成熟项目而非极早期可参与标的。）, @naviali386（个人空投/测试网任务推广号，转发第三方活动，非项目方官号。）, @voutwallet（Bitcoin RGB 钱包产品官号，2023 年起运营且功能已上线，属成熟基础设施而非极早期首发。）, @caleb_banister（LayerZero 联合创始人个人账号，零散闲聊，非项目官号。）, @Testnetly（测试网教程聚合媒体号，内容为他方项目导流，本身不是可参与的极早期首发项目。）, @arilitan（LayerZero 前高管个人账号，仅个人言论与转推，非项目官号。）, @amiasmg（QED 合伙人个人号，纯 fintech/VC 观点输出，非打新项目官号。）, @QEDInvestors（传统 fintech 风投机构官号，仅有行业报告与播客，无可参与的早期打新标的。）, @Bakxys（LayerZero CBO 个人号，ATLAS 已正式上线，属成熟项目动态而非早期可参与。）, @blakecduncan（Alchemy 工程师个人账号，纯以太坊技术讨论，非项目首发官号。）, @LoopScale（Solana 链上借贷协议已成熟运营多年，多个金库已上线数月，并非极早期且无新开盘或 mint 预告。）, @HalseyHuth（个人号的发推内容以个人观点和推荐为主，并非项目官方账号，按规则不收个人号。）, @PayBox（PayBox 的产品已上架，支持 iOS、Android、桌面和网页端，为 AI Agent 提供钱包与卡，属于成熟在运产品，并非极早期项目。）, @omniriskio（该账号内容全部为风险管理或行为学教育类文案，没有发币、mint、白名单或预售线索，不属于打新项目。）, @ryanzarick（该账号是 LayerZero Labs 联合创始人的个人账号，并非单项目极早期官方推特，按规则不收个人号。）, @SteakhouseFi（Steakhouse 是一家机构级金库与顾问机构，2022 年起成熟运营，托管 TVL 较大，既没有发行新币，也没有宣布早期参与。）, @reservoir_xyz（该账号对应的金库产品 Agua 已上线 4 个月且 TVL 超过 2000 万美元，虽然曾有“首个金库上线”的早期预告，但已过上线阶段，不是新可参与的打新机会。）, @superstakefun（该账号所属的 SuperStake 是已在运营的链上游戏和创作平台，Doge Mode 已上线并已发放创作者分成；按规则，游戏类项目不收录，而且其中没有新的 mint。）, @SolguruNFT（该账号是 KOL 和社群管理员个人账号，内容是 NFT 吐槽及 alpha 群评论，不是项目官方推特，且没有自己项目的 mint 预告，按规则不收个人号。）
- 404/失效 (1): @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3341)：ufNext=2897, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['挖矿']
