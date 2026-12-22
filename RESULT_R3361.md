# RESULT R3361

- 时间：2026-12-23 04:01 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 134（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 2、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 116.468 -> 116.455 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 780 -> 830 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=44 nonNft=42 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=37)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=362, bytes=2884054)

## 新收录 (1 张)

- pallnetwork｜Pall Network｜@Pallnetwork｜挖矿｜focus:false｜links.x=https://x.com/Pallnetwork｜官号于 12-23 自己发布「重大公告 coming soon」，并号召继续挖矿保持活跃，属于官方预告、仍可参与的极早期项目，予以收录（没有具体钟点不影响）。

## 观察 / 拒绝

- watch (1): @StarkQuanta（命中基础设施/Marketplace 规则兜底转 watch | DS原判: Starknet 无许可 NFT 发射台（台子），官号极早期（12-08 建号）且 Genesis 付费 STRK mint 仍可参与。）
- reject (32): @IamSonnyPhiri（个人散户账号，仅在评论 #LitVM 主网延期并晒自己部署的测试代币，非项目官号且无任何可参与的 mint/预售入口。）, @RicpBkk（创始人个人号，内容是 RustMine（用 AI 代理团队写代码）的日常开发日志，非链上发行、发射台或可参与打新项目。）, @moonxfi（$MNX 已在 12-23 于 bankrbot 上线并产生成交与趋势榜，属已发币上线，按新门槛「已发币上线仍不收」排除。）, @rushb_game（浏览器游戏（游戏类按新门槛硬排除），虽官号 tw=27/fwing=2 极早期且仍在发预告，但链上代币与 Stock Case 已上线开箱，非可参与的发射台/打新。）, @maude1x（个人创始人号，安利的是消费级内容/思维训练 App（Diverge），无链上发行、代币或任何打新参与要素。）, @kestreltrade（$KESTREL 已上 Gate、Bitget Alpha、OKX/Binance 钱包并完成首笔回购销毁，属已发币上线并进入上币运营阶段，不收。）, @floxdevelopment（企业级开发环境/软件供应链工具（Nix 可复现环境、Flox Enterprise），与加密发行、打新无关。）, @BenFutor（个人号，最新仅宣布加入 OpenAI Startups 团队，无项目官号定位与任何打新内容。）, @userzeroagent（$USERZERO（5zqj…pump）已在 Solana 上线交易且平台「Launch a Coin」已 live，属已发币上线代币/台子，按新门槛不收。）, @Bubbles__Queen（个人生活向账号（咖啡、艺术、家庭日常、天气闲聊），无项目定位与任何打新/挖矿内容。）, @SigilCatZec（ZEC 上猫咪主题游戏，代币已流通并已发放奖励，属游戏类且非极早期可参与打新。）, @perptools（DEXTools 官方永续 DEX，已成熟运营且 $TOOLS 已存在，非极早期。）, @100（AI/营销品牌号（hun.do），无代币、mint 或链上参与入口，不构成打新。）, @CubaneSpace（企业级 FHE 机密执行 L1 基础设施，无代币、无 mint 或测试网参与入口。）, @jimrisner（个人创始人号，在推 SaaS 产品 Heyo，与加密打新无关。）, @Sextus_Sensus（$SENSE 已在 Solana 上线交易并完成回购销毁，属已发币项目，非极早期。）, @Testnetly（第三方测试网攻略聚合号，无自身代币或首发资产预告，非打新标的。）, @RollAMate（EVVM 虚拟链/合约层基础设施，无代币、无 mint 或参与入口，基础设施不收。）, @OutlawChain（$OUTLAW 已于 12-23 通过 bankrbot/Torchpad 上线交易，属已发币上线而非预售窗口。）, @hackhackai（Solana AI 审计工具已上线，并通过免费预审获客，属于安全基础设施服务，没有打新或挖矿参与入口。）, @usebido（Bido 是 Colosseum 孵化的企业采购 SaaS 项目（已获 25 万美元融资），没有代币发行或打新参与入口。）, @Peplord（PulseChain、HEX 社区与行情内容号（曾运营 PulseTickers），属于媒体和 KOL 号，不是项目官号。）, @CrusherHODL（PulseChain 个人 KOL 和 YouTube 号，内容为喊单与社区情绪，没有项目发行信息。）, @QRLedger（QRL 是从 2017 年起运行的抗量子 L1 老项目，主网与代币早已上线，不是极早期项目。）, @bittensor（Bittensor（TAO）是已经上线的成熟 AI 网络，该号 0 条原创、仅转推，不是极早期项目。）, @PQabelian（Abelian 是 2022 年推出的抗量子隐私 L1，$ABEL 已经流通，属于老项目，不是极早期。）, @QANplatform（QANplatform 是 2019 年以来的老牌抗量子 L1，主网和 QANX 已经上线，不是极早期项目。）, @cellframenet（Cellframe 是 2018 年起的老项目，节点 5.8 已转为稳定版，代币早已流通，不是极早期项目。）, @quranium_org（Quranium 是 2024 年成立的老牌量子抗性 L1，主网与代币均已上线，官号仅做科普宣发，非极早期可参与打新项目。）, @dr_pegger（PulseChain 生态个人分析师/KOL，内容为宏观论点与社区呼吁，非项目官号。）, @VexicanHexican（HEX/PulseChain 社区个人号，内容为喊单与 #FreeRH 声援，无项目发布。）, @DeFiTriggs（PulseChain 生态个人 KOL，推文为代币喊单与行情点评，非项目官号。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3362)：ufNext=830, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['台子/Meme']
