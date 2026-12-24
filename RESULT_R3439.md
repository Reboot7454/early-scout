# RESULT R3439

- 时间：2026-12-24 21:16 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 156（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 62）
- GetXAPI: balance_total 115.175 -> 115.172 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 1, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1563 -> 1613 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=65 nonNft=64 | keywordSentToDs=21 | nonKwSentToDs=10 (probed=59)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=1 | dsFallback=false
- docsSynced: true (candidates=414, bytes=2971843)

## 新收录 (6 张)

- sepiaink｜Sepia｜@SepiaInk_｜打新｜focus:false｜links.x=https://x.com/SepiaInk_｜极早期官号（tw=4、fwing=8），有独立官网并已发布产品上线预告，仍可参与
- octowatchink｜OCTO｜@octowatchink｜打新｜focus:false｜links.x=https://x.com/octowatchink｜极早期官号（tw=2、fwing=5），有官网并发布coming soon预告，仍可参与
- velumagent｜Velum｜@Velumagent｜打新｜focus:false｜links.x=https://x.com/Velumagent｜极早期官号（tw=2、fwing=2），有官网与AI agent隐私支付定位，发布预告内容
- motifsdotfun｜Motifs｜@motifsdotfun｜台子/Meme｜focus:false｜links.x=https://x.com/motifsdotfun｜Ink 上极早期代币发射台（账号创建仅 2 天、111 粉），官号明确预告「opening soon」后现已上线，仍可自由发币参与
- rafecoder｜vectdotfun (via Rafe)｜@Rafecoder｜台子/Meme｜focus:false｜links.x=https://x.com/Rafecoder｜创始人官号（162 粉、24 推）刚发布 X Layer 上抗量子代币发射台 vectdotfun，无可买代币、仍处可参与极早期
- chefdotfun｜chef.fun｜@chefdotfun｜台子/Meme｜focus:false｜links.x=https://x.com/chefdotfun｜Base 上极早期发射台（12-23 才上线），官方已开放 Cook a coin 的自主一键发币，手续费公开分成，仍可参与，按发射台收录。

## 观察 / 拒绝

- watch (1): @onfuzzyio（本轮重新判断：官号于 12-23 新建、官网可用，bio 自称 3,333 个 Solana 资产，「live」说法模糊，但零推文，无法确认是否仍有份额可参与，因此列为 watch。）
- reject (24): @Jackisnotinabox（个人KOL号，非项目官号，无打新/发射台信息）, @ethenaintra（个人挖矿/交易号，非项目官号，无打新发射台信息）, @0ctochan（Kraken品牌大使个人号，非项目官号）, @BlotWTF（已发币上线（$BLOT有CA），非极早期新项目）, @GerardGamba（个人KOL号，讨论Solana游戏与meme，非项目官号）, @ximflow_ai（$XMF已正式发币上线（有CA），非极早期未开盘项目）, @PonflashAPI（已发币$PONFLASH（有CA）且为套利工具，非极早期未开盘项目）, @zodl_app（Zcash 官方手机钱包，2.2 万粉、1538 推，属成熟基础设施产品无打新机会）, @yourfriendSOMMI（个人 KOL 号，12.8 万推、4.2 万粉，只有行情与情绪吐槽，无项目与参与机会）, @dr_pegger（PulseChain 个人分析师号，内容为生态叙事与观点，无新发行可参与）, @CrusherHODL（PulseChain 个人链上分析 KOL，2.6 万推，只有代币列表与观点，无发行机会）, @clanker_world（成熟代币发射台官号（3.7 万粉、570 推、已发超 150 万币），非极早期）, @CryptoCoffee369（PulseChain 内容 KOL（5.6 万粉、2.4 万推），社媒评论号，无项目发行）, @CryptoPulse_369（PulseChain 个人投资者号，内容为行情与持仓观点，无项目线索）, @Peplord（PulseChain 数据/内容 KOL，做 PulseTickers，属已有项目与评论号）, @kaepora（这是个人号（密码学研究者），内容为 Anthropic 审计博文和个人解谜游戏，没有代币或打新活动，不符合两条收录要求。）, @commonwarexyz（commonware 是开源加密或共识基础设施项目，推文基本只有外链，没有打新、预售或可参与份额，属基础设施类，排除。）, @SOCKETProtocol（这是成熟跨链路由或支付基础设施（Socket、Bungee），有 4.7 万粉丝，上线多年，没有极早期可参与份额，属基础设施老项目。）, @Dialectic_Group（这是加密投资或研究机构（DeFi Bench 评测），不是打新项目，也没有可参与份额。）, @hryhorii77（这是 Base 上 afterbook 的创始人个人号，项目已上线，x402 接口持续迭代，属个人号与已运行项目，不收。）, @PairSync（这是股票与永续合约配对交易数据 API，属于行情分析类工具，不是代币发射，且股票行情类撞名不算 Tape。）, @mayan（这是 2022 年就已上线的跨链 swap 协议（solver 跨链），属于成熟基础设施，没有极早期可参与份额。）, @TacBuild（TAC 是已主网上线并完成代币兑换的 TON 生态 EVM 链，且 12-21 出现 TON<>TAC 桥安全事件，属老项目且非打新。）, @nodemonkes（这是 2023 年 2 月发射的比特币 Ordinals 蓝筹 10k 合集，早年就已发行完毕、成为老项目，且官号最新内容只有 Ledger 安全警告和 Silent Payments 功能更新，没有仍可参与的极早期机会，按规则不收录。）
- 404/失效 (3): @https, @twinlockfun, @particxle
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3440)：ufNext=1613, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['打新']
