# RESULT R3438

- 时间：2026-12-24 20:46 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 143（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 115.184 -> 115.182 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 5, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": ["Hatch (@Hatch_on_Sol) · 12-24 20:53 CST"]}
- ufCursor: 1513 -> 1563 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=61 nonNft=60 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=43)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=409, bytes=2965536)

## 新收录 (9 张)

- buffkithq｜buffkit｜@buffkithq｜打新｜focus:false｜links.x=https://x.com/buffkithq｜官号12-21新建、仅2条推文，12-22首发即宣布buffkit公测上线（15k浏览），有独立官网且可立即参与，属极早期官号预告。
- soroexyz｜Soroe｜@soroexyz｜打新｜focus:false｜links.x=https://x.com/soroexyz｜官号12-23新建，12-24宣布测试网已上线并给出领测试币、连钱包的完整参与步骤，仍可参与、符合极早期两条门槛。
- vessfinance｜Vess Finance｜@vessfinance｜打新｜focus:false｜links.x=https://x.com/vessfinance｜官号自身 bio 明写「The Everything App, coming soon」，属官号自己发出的早期预告，虽无具体钟点仍应收录。
- moneomarkets｜Moneo｜@MoneoMarkets｜打新｜focus:false｜links.x=https://x.com/MoneoMarkets｜官号12-23新建，已上线 Ink 上预测市场（纸面资金压测）、贴出 $MONEO 合约并公布空投链接，极早期且仍可参与。
- octetink｜Octet｜@octetInk｜打新｜focus:false｜links.x=https://x.com/octetInk｜官号 bio 明确写「Coming soon on Ink」并给出产品定位，属官号自发早期预告，虽无钟点仍收录。
- 0l1xwv｜BTB AI｜@0l1xwv｜台子/Meme｜focus:false｜links.x=https://x.com/0l1xwv｜极早期发射台官号，已官宣平台币发射时间且仍处早期
- hatch-on-sol｜Hatch｜@Hatch_on_Sol｜台子/Meme｜focus:false｜links.x=https://x.com/Hatch_on_Sol｜极早期Solana发射台官号，官宣1小时后上线
- qorbitfamily｜QORBIT｜@qorbitfamily｜台子/Meme｜focus:false｜links.x=https://x.com/qorbitfamily｜X Layer 上的后量子（ML-DSA-65）签名发射台官号，账号极早期，已可实测发币和交易；官号仍在预告 PSQ 验证器与中文/移动钱包升级，因此收录。
- ichorfun｜Ichor｜@ichorfun｜Elysium 生态｜focus:false｜links.x=https://x.com/ichorfun｜官号明确定位为 Enter_Elysium 上的免许可发射台，并给出具体部署机制（曲线满额后 LP 锁进 Uniswap）；Vials 早期名单要求留 0x，参与者仍可加入，且仅 4 推 13 粉极早期，因此收录。

## 观察 / 拒绝

- watch (1): @onfuzzyio（官号 0 推文，仅 bio 称 Solana 上 3,333 个 fuzzy 已 live，官号未发布任何预告，也无法确认是否仍可参与，因此先列 watch，下轮重新判断。）
- reject (24): @brrrgrrrz（个人交易员 KOL 号，内容为 BTC 行情与叙事评论，非任何项目官号。）, @GerardGamba（个人 KOL 号，推文多为 shill 他人代币（pump.fun 合约、404Inscribe 等），非项目官号。）, @Payward（Kraken 母公司（2013年起的成熟机构）产品线，xPO 私人市场代币化虽1月开窗但属老机构业务，不符合极早期打新。）, @Stowaways（2009年创建的 Myspace 音乐/乐队账号，0推文，与加密打新无关。）, @0xVantaa（个人研究/KOL 号，推文全为对 Venice 生态、$LIQ/$SEED/$VVV/$RATTLE 等他人代币的评论，非项目官号。）, @amiasmg（QED 合伙人个人号，仅发创投/金融科技观点，非项目官号）, @SIMANLABS（加密孵化/营销服务机构，推文为行业评论与祝贺，非打新项目）, @zodl_app（Zcash 官方钱包，产品成熟（22K 粉、1538 推），非极早期新项目）, @ApexRisingio（多链 DEX/永续/发射台已发币 $APEX，8007 推的老项目，非极早期）, @QEDInvestors（全球 fintech VC 机构号，内容为投资观点与行业报告，非加密打新项目）, @DogiDrc20（DOGI 为 2023 年 Dogecoin 首个 DRC20，已公平铸造并在流通，属老币）, @Bakxys（LayerZero Labs CBO 个人号，非项目官号，无打新动作）, @LayerZero_Labs（LayerZero Labs 官方机构号，ZRO 已发币的成熟大项目，非极早期）, @clanker_world（Base 上成熟 Meme 发射台，已发射超 150 万币、57K 推，非极早期）, @Rafecoder（vectdotfun 创始人个人号，项目已上线（building→live），非项目官号非极早期）, @blakecduncan（Alchemy 员工个人号，非项目官号，无打新动作）, @kaepora（知名密码学家个人号，非项目官号）, @LoopScale（已上线借贷协议老项目，非极早期）, @commonwarexyz（基础设施/研究项目，非打新标的）, @HalseyHuth（个人号，非项目官号）, @PayBox（已上线产品，非极早期打新）, @kleffew94（个人号，非项目官号）, @chefdotfun（已发币上线($CHEF)，非极早期）, @caleb_banister（LayerZero 联创的公开个人号，推文多为「accurate」等零散互动和玩笑内容，无任何新项目或打新预告，个人号不收。）
- 404/失效 (3): @https, @marygooneratne, @twinlockfun
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3439)：ufNext=1563, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['Elysium']
