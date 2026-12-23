# RESULT R3372

- 时间：2026-12-23 09:31 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 139（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 116.265 -> 116.264 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 2, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": ["Green Candle Gecko ($GCG) (@Greencandlegeck) · 09:36 CST"]}
- ufCursor: 1330 -> 1380 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=62 nonNft=59 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=41)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=364, bytes=2889378)

## 新收录 (4 张)

- twilightlabs｜Twilight｜@twilightlabs｜打新｜focus:false｜links.x=https://x.com/twilightlabs｜官号亲自宣布 Playground 与 SDK 上线并可申请接入，属极早期且仍可参与，按新门槛收录。
- hoodhashmine｜HoodHash｜@Hoodhashmine｜挖矿｜focus:false｜links.x=https://x.com/Hoodhashmine｜极早期官号（tw=1、fwing=0），官号自宣浏览器挖矿协议 $HASH 即将上线 Robinhood Chain，仍可参与。
- greencandlegeck｜Green Candle Gecko ($GCG)｜@Greencandlegeck｜打新｜focus:false｜links.x=https://x.com/Greencandlegeck｜官号自报 T-5 分钟开盘（约 09:36 CST），Solana fair launch、mint/freeze 撤销、0 税，极早期仍可参与。
- krakinkxyz｜KrakinK｜@Krakinkxyz｜台子/Meme｜focus:false｜links.x=https://x.com/Krakinkxyz｜Ink 上的极早期代币发射台（fol=1、fwing=5），V2 刚上线仍可发币参与，按发射台同类先例收录。

## 观察 / 拒绝

- watch (1): @boroboro_roboto（12-14 新建账号但零推文、无官网与项目定位，未见官号自发的预告，暂列观察待复评。）
- reject (29): @rushb_game（浏览器游戏已上线运行并已发 Solana 代币，属游戏类已开跑项目，不是打新。）, @DRPC777（个人 KOL/分析师号，推文为个人观点与 AI 工具转推，非项目官号。）, @neham_jain（个人工程师号，内容为 AI 模型与开源项目，非加密打新项目官号。）, @quackle_io（AI 助手互联工具官号，无代币、无空投或参与入口，属非加密基础设施。）, @antonzoi（个人创始人号，推文为 Quackle 体验与数学随想，非项目官号。）, @0xAlee_9（个人 NFT 作者号，自发的 $LEO memecoin 已开盘上线，属个人号且已上线。）, @SoliXBT（个人 KOL 推广号，推文为项目推广与行情闲聊，非项目官号。）, @briancheong（个人建号分享 Agent Exchange Protocol 构想，属个人号且为 AI 网络基础设施，非加密打新。）, @Quotrons404（ERC-404 系列已上线并在 OpenSea 大量成交，属已发币老项目，非极早期可参与。）, @TruePrintSeal（链上研究/情报平台，产品 2027 年才上线，属基础设施研究号，非打新项目。）, @amiasmg（QED Investors 合伙人个人号，非项目官号，属个人/VC 号。）, @ZKGraph（已发币（Solana 上 pump 合约地址已公布、代币锁仓），属已上线项目，非极早期。）, @Brokers_on_Ink（Ink 链 NFT 项目已上线并运行 Perps beta，属已发币老项目。）, @QEDInvestors（风投机构官号，发布行业报告与投资观点，非打新项目。）, @squinkfun（Ink 链 NFT 项目已发币 $SQUINK 并运营已久，属老项目。）, @Bakxys（LayerZero Labs CBO 个人号，非项目官号。）, @Testnetly（测试网聚合/任务导航平台，属工具基础设施，非打新项目。）, @LayerZero_Labs（ZRO 已上线多年的成熟官方号，本轮仅发布国库增持公告，非极早期、无可参与打新窗口。）, @CrowLabai（已上线运营的 Solana meme 数据终端（收取 0.8% 交易费），不是极早期发射台或未开盘代币。）, @blakecduncan（个人号（Alchemy 工程师），推文为以太坊/账户抽象技术评论，无项目官号预告或可参与活动。）, @Peplord（PulseChain/HEX 资讯型 KOL 号（近 9000 推），非项目官号，也无极早期可参与机会。）, @CrusherHODL（内容创作者个人号（YouTube 为主），仅做 PulseChain 情绪与视频转发，无打新或发射台。）, @LoopScale（Solana 上成熟借贷协议（3.6 万粉、多产品长期运营、已发币），不属极早期新收录范围。）, @QRLedger（2017 年即上线的老牌后量子公链，本轮内容为圣诞活动与科普，不属极早期新收录。）, @HalseyHuth（个人号（Moonpay/Paybox 建设者、投资人），推文为 AI 与行业评论，无项目官号预告或参与入口。）, @PayBox（AI Agent 钱包基础设施且产品已上线多端，非极早期打新项目。）, @bittensor（知名老项目已发币上线，官号近 20 条全为转推、0 条原创，非极早期。）, @kleffew94（个人账号（x402 作者 Kevin），非项目官方号，无 mint/预售信息。）, @PQabelian（抗量子隐私 Layer1 已上线并发行 $ABEL，属老项目，非极早期。）
- 404/失效 (1): @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3373)：ufNext=1380, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['GO盘']
