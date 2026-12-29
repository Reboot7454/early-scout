# RESULT R3680

- 时间：2026-12-30 00:16 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 142（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 109.783 -> 109.773 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 1, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1145 -> 1195 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=43 nonNft=41 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=42)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=445, bytes=3053031)

## 新收录 (1 张)

- heycell｜Cell｜@heycell｜打新｜focus:false｜links.x=https://x.com/heycell｜极早期官号（tw19、fwing5），有独立官网与明确产品定位，首条推文高浏览高互动，属官号预热。

## 观察 / 拒绝

- watch (3): @OnzoreAI（具身智能 R&D 官号但 0 推文、无官网、无任何预告，暂列观察。）, @luciaprotocol（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 官号，Pre-TGE 空投 Season1 进行中、closed beta 开放参与，$LCI 尚未发币。）, @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: DogeOS 上极早期发射台官号，测试网已开放可参与，官号持续发布 testnet 公告。）
- reject (30): @TheAntAcademy（2022 年老号，NFT 教育/分析 KOL，非极早期打新项目。）, @chibineko_eth（已发币上线 dexscreener，属已上线 meme，非极早期可参与。）, @Kryptonsfun（已发 CA 上线（Kryptons 2.0 已部署 Arbitrum），属已上线项目。）, @lewilldur（个人 NFT 收藏/艺术号，非项目官号。）, @OmegaXReview（个人评论号，无项目/无打新信息。）, @MOSS_Create（AI 视频创作工具平台，非打新/发射台，且非极早期。）, @darshanraju（X 员工个人号，非项目官号。）, @roshrav（个人号，无项目/无打新信息。）, @Treggs6（个人号/KOL 谈 Launch to Seed 与代币观点，非项目官方推特，个人号不收。）, @amiasmg（QED 投资人个人号，内容为 fintech/AI 观点，非项目官方号。）, @SuperWalk_（2022 年上线、$GRND 已流通的老 Move-to-Earn 项目，非极早期。）, @OnChainGm（2025 年起的钱包/水龙头聚合工具台，非极早期打新项目。）, @QEDInvestors（老牌 VC 机构号，内容为 fintech 行业报告，非打新主体。）, @IsletOnline（澳洲文学刊物账号，与加密/打新无关，属撞名关键词。）, @Bakxys（LayerZero Labs CBO 个人号，个人号且 LayerZero 已发币，非极早期。）, @LayerZero_Labs（LayerZero Labs 官号但项目与 $ZRO 早已上线，不属极早期。）, @blakecduncan（Alchemy 工程师个人号，内容为技术观点与以太坊讨论，非项目官号且无任何 mint 或预售动态）, @LoopScale（已上线运营的链上信贷/借贷协议，多个金库与市场在运行，属成熟 DeFi 项目而非极早期打新）, @HalseyHuth（个人号，内容为 x402、Agent 工具与投资观点，非项目官方账号且无 mint 信息）, @PayBox（已上线多端（iOS/Android/Desktop/Web）的 Agent 钱包产品，无代币发行或极早期参与入口）, @kleffew94（个人号（x402 合著者、前 Coinbase/Replit），内容为 Agent 界面与产品观点，非项目官号）, @caleb_banister（LayerZero Labs 联创个人号，仅少量玩梗推文，非项目官号亦无新发行）, @arilitan（前 LayerZero COO 个人号，几乎全为转推，无项目方公告与参与入口）, @omniriskio（加密风险情报/行情分析内容号，全为观点帖，无代币发行、mint 或预售预告）, @spinor_（个人 KOL 观点号，转述 Hyperliquid/Elysium 生态看法，非项目官号且未公布具体部署或开盘）, @mynt_josh（MCGlive 创始人个人号，发持仓配置与代币观点，非项目官号且无 mint 或预售信息）, @dogdamassa（$DOG（Bitcoin Rune，2023 已上线）的社区附属号，最新只有 2 条原创且多为转推喊单，无任何新发行、mint 或预售预告，属于已发行项目的 Meme 社区号，不属于极早期新项目。）, @ianai_lab（该号是 $DOG 社区中文内容或数据类 KOL，每天发布「历史上的今天」、BTC 行情相对强弱分析和钱包安全科普，没有项目主体、也没有早期参与入口，因此不属于打新标的。）, @TangoTango（该账号有 0 条原创推文，20 条全是转推，内容以 $DOG、Runes 和 Ordinals 的个人持仓喊单为主，属于个人号，没有项目或参与入口。）, @Jova_Beta（该号反复推广已在 Solana 上流通的 $DOG 桥接代币（dog1viwbb...），内容属于典型的已上线代币喊单和个人号，没有新发行、mint 或白名单预告，因此不符合「极早期仍可参与」的门槛。）
- 404/失效 (3): @Owlsnft, @https, @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3681)：ufNext=1195, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['挖矿']
