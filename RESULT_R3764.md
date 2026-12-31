# RESULT R3764

- 时间：2026-12-31 18:31 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 145（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 108.506 -> 108.504 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2228 -> 2278 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=55 nonNft=52 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=45)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=397, bytes=3001466)

## 新收录 (1 张)

- onchainmono｜MONO｜@onchainmono｜打新｜focus:false｜links.x=https://x.com/onchainmono｜极早期官号仅 1 条带图预告且有独立官网，按极早期图片预热规则收录。

## 观察 / 拒绝

- watch (1): @turretobelisk（命中基础设施/Marketplace 规则兜底转 watch | DS原判: X Layer 极早期发射台官号，Discord 进 alpha-1，零平台费发币且仍可参与。）
- reject (32): @EliasAMurphy（个人账号且 0 条推文，非项目官号。）, @PaXiniTech（$PAXINI 已在 X Layer 上线，属已发币项目，不收。）, @x098KIT（个人 NFT 账号，无项目预告，以抽奖转推为主。）, @0xnag1（个人 KOL 或 Shitposter 号，非项目官号，无打新预告。）, @spark888（中文交易 KOL，分享 X Layer 打土狗心得，非项目官号。）, @Franky7（个人杂谈号，内容为体育、AI 与抽奖，无项目预告。）, @MMMusol（个人宏观或 AI 博主，非项目官号，无打新预告。）, @bibisister0508（中文社区 KOL，内容为新年互动，非极早期新项目官号。）, @Treggs6（个人号，内容为投资观点与项目推广，非项目官号。）, @amiasmg（QED 合伙人个人号，非项目官号。）, @StarknetBro（Starknet 社区 KOL 号，非项目官号。）, @greg0046（Monad 生态新闻聚合 KOL 号，非项目官号。）, @Tokenized99（Pi 挖矿推广个人号，非项目官号。）, @prismprotocolhq（主网已上线并已发币，非极早期。）, @luciaprotocol（已发币并开启空投，非极早期。）, @QEDInvestors（VC 机构号，非项目官号。）, @StarkMoustache（已发币 meme 项目，非极早期。）, @Bakxys（LayerZero CBO 个人号，非项目官号。）, @LayerZero_Labs（LayerZero 官方号，ZRO 早已发行上线，属老项目，不属极早期新打新。）, @blakecduncan（个人号（Alchemy 工程师），非项目官号，无任何打新或早期发射信息。）, @LoopScale（Loopscale 已是运营中的 Solana 链上借贷协议，有成熟产品与金库，非极早期新发。）, @HalseyHuth（个人号（MoonPay/PayBox 成员），内容为个人观点与生态点评，非项目官号。）, @PayBox（PayBox 已是 4.5 万粉的成熟 AI Agent 钱包产品，多平台上线，无极早期发行或参与窗口。）, @kleffew94（个人号（x402 合著者、前 Coinbase），内容为个人技术观点，非项目官号。）, @caleb_banister（LayerZero 联创个人号，非新项目官号，无早期打新要素。）, @arilitan（个人号（前 LayerZero COO），内容为个人生活与转发，非项目官号。）, @antseed（Antseed 已发行 ANTS 代币并运行质押网络（AIP-8 已生效），属已上线项目，非极早期。）, @DefinitiveFi（Definitive 已是 2.7 万粉的跨链高级订单交易平台，被 OpenSea/Matcha/Nansen 集成，非极早期。）, @repponet（代币已上线并有约1M ARR、回购销毁等成熟运营数据，属已发币老项目，非极早期可参与）, @omniriskio（AI风险情报/科普内容号，无官号代币发射、mint或预售预告，不属打新标的）, @nadoHQ（主网已上线的永续/现货交易所（Kraken团队，Ink链），属成熟台子，仅办交易赛无新发射）, @mboilyETH（个人号（比特币生成艺术家），DMT-CENT拍卖已结束，无官号新mint/预售预告）
- 404/失效 (1): @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3765)：ufNext=2278, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['打新']
