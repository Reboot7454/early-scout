# RESULT R3442

- 时间：2026-12-24 22:47 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 149（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 115.114 -> 115.108 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1713 -> 1763 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=62 nonNft=62 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=49)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=4 | dsFallback=false
- docsSynced: true (candidates=416, bytes=2974486)

## 新收录 (2 张)

- pulse256xyz｜Pulse256｜@pulse256xyz｜打新｜focus:false｜links.x=https://x.com/pulse256xyz｜官号明确公告 12-28 15:00 UTC 在 Base 开启 fair-launch Genesis，极早期且仍可参与
- vexlorebot｜Vexlore｜@Vexlorebot｜打新｜focus:false｜links.x=https://x.com/Vexlorebot｜官号自述量子抗性链测试网已运行、主网 soon，仍处极早期且可参与，按官号预告收录。

## 观察 / 拒绝

- watch (1): @SharksOfInk（该项目是Ink上极早期官号（粉丝2、创建当日、0条推文），但目前没有任何mint、预售或参与方式的预告，先列watch观察，下轮重判。）
- reject (31): @ethenaintra（该账号是个人矿工KOL（独行矿工），仅分享BNT挖矿收益测算与观点，并非项目官方账号，也没有新mint或预售信息。）, @0ctochan（该账号是个人Degen账号，自述为Kraken品牌大使，推文为日常互动和转图，无项目发行或早期参与信息。）, @BlotWTF（该项目是Ink上的流动性池产品，$BLOT已发币并有CA与质押，官网可用但官号有0条原创，属于已上线项目。）, @GerardGamba（该账号是个人交易KOL，推文以喊单和讨论solana meme、AI游戏项目为主，并非项目官方发行账号。）, @Jackisnotinabox（该账号是Ink与Nado生态的个人开发者KOL，内容为产品体验和测试网互动，不是独立新项目的官方账号。）, @stehendie（该账号是个人交易账号（Bagworker），分享盈利与solana meme持仓，无项目官方发行信息。）, @OfficialZeroFi（该项目主网已于12-24上线，ZFI与zXMR已在Uniswap和Hyperliquid交易，属于已发币上线项目。）, @GasspasCat（该项目是$GASS的官方账号，$GASS为已发行交易的Matt Furie猫主题meme，近期仅发布叙事诗，无新mint或预售。）, @TheUnboundNFT（该项目的免费NFT mint与Reveal已于4-5月结束（Free mint live、Reveal live），现仅剩抽奖活动，参与窗口已过。）, @amiasmg（QED 投资人的个人号，不是项目官号）, @Poly_Perps（Polymarket Perps 已上线交易产品，非极早期打新）, @QEDInvestors（老牌风投机构官号，非打新项目）, @zodl_app（Zcash 钱包已上线运营多版本，非极早期机会）, @Bakxys（LayerZero CBO 个人号，非项目官号）, @clanker_world（成熟发币平台（已超 150 万币），非极早期项目）, @LayerZero_Labs（LayerZero 官方账号，已有代币 ZRO，非极早期打新）, @QFEX（QFEX 永续合约交易所已上线运营，非极早期）, @blakecduncan（Alchemy 员工个人号，非项目官号）, @extendedapp（Perp DEX 已稳定运营，XTEN 已发放并回购中，属已发币成熟项目，非极早期。）, @popdex_（Perp DEX 已上线运营，交易赛与大使计划长期进行，非极早期新盘。）, @kaepora（个人 KOL/密码学者账号，非项目官号，且无任何发射信息。）, @LoopScale（Solana 借贷协议已有多市场与金库在运营，属成熟 DeFi，非极早期。）, @mintmeproject（2018 年即运营的代币发行与交易所平台，仅做存量代币上架，非极早期。）, @HalseyHuth（个人账号（MoonPay/PayBox 成员），非项目官号，无发射信息。）, @commonwarexyz（区块链基础设施（Rust 组件库）官号，无代币与发行计划，不属打新。）, @PayBox（面向 AI Agent 的钱包与支付产品，已多端上线且体量成熟，非极早期。）, @kleffew94（个人账号（x402 共同作者、前 Coinbase），非项目官号，无发射线索。）, @caleb_banister（LayerZero 联合创始人个人号，非项目官号，无新项目预告）, @Dialectic_Group（老牌加密基金机构号，非极早期打新项目）, @arilitan（前 LayerZero COO 个人号，无项目预告）, @hryhorii77（个人开发者号，afterbook 为已上线产品，非极早期打新）
- 404/失效 (3): @https, @marygooneratne, @twinlockfun
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3443)：ufNext=1763, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['GO盘']
