# RESULT R2807

- 时间：2026-12-11 13:07 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 153（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 14.416 -> 14.265 | spendUsdEst≈0.1510
- smartFollow: {"calls": 18, "newHits": 2, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1133 -> 1183 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=41 nonNft=37 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=57)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=410, bytes=3222860)

## 新收录 (3 张)

- portals-xyz｜Portals｜@Portals_xyz｜台子/Meme｜focus:false｜links.x=https://x.com/Portals_xyz｜项目官号极早期（2 条推文/4 关注）发布 HIP-4 预测市场部署器视频预告，有独立官网，仍早期可参与。
- wolfdexlitvm｜WolfDEX｜@wolfdexlitvm｜台子/Meme｜focus:false｜links.x=https://x.com/wolfdexlitvm｜LitVM 测试网上的极早期 DEX 与 WolfPad 发射台，交易/流动性/任务积分均可参与，主网尚未上线，符合“台子/Meme 极早期且仍可参与”。
- slonana-com｜Slonana｜@slonana_com｜台子/Meme｜focus:false｜links.x=https://x.com/slonana_com｜自建 SVM L1 仍在测试网阶段，官号公开喊“join testnet”并推 SLON 空投 Wars 页，属于极早期仍可参与的链级打新标的。

## 观察 / 拒绝

- watch (2): @RyleyOh（Art Blocks 工程师个人号，ChatEVM 免费铸造已上线，属个人项目非项目官号，先列观察。）, @TheMazeOS（DogeOS 上极早期迷宫竞速游戏（tw=34、fol=5），代币明确说“尚未加入游戏、后续更新再加”，本体是游戏且无 mint，先列观察等代币/发行口径明确。）
- reject (29): @zhygis（个人号，只聊 AI harness/工作流观点，无项目官号预告，也无任何可参与的发行。）, @kellyjgreer（投资人个人号，聊算力与电力资产，无项目官号、无 mint/白单预告。）, @taylormalfitano（个人研究号首帖卖 2027 展望报告，属付费研报订阅，非链上打新。）, @daraladje（Delphi 创始人个人号，宣传已上线 Delphi 网络，属成熟产品非极早期打新。）, @sanchitmonga22（AI 推理基础设施 CEO 个人号，属基础设施/个人号，无打新与参与入口。）, @Gambla100x（个人 degen 号，随手贴 Solana 合约地址与梗图，无项目官号定位与预告。）, @zihan_kalism（空投/大使类 KOL 号，转发他人活动与优惠码，非项目官号且无可参与首发。）, @0xbiswasweb3（链上研究/喊单个人号，转述 T0 发射台 mint 进行中，非项目官号，按规则不建卡。）, @Dogepay_DRC20（DPAY 已是上线运行的 DRC-20 代币，且 dpaymarket 交易市场已投入使用；这属于已发币的老项目，不是极早期打新。）, @FireblocksHQ（机构级托管/基础设施巨头，成立多年且与打新无关，属于明确排除的基础设施类。）, @BitcoinPuppets（2022 年即已成立的 BTC NFT 老项目社区号，只发艺术视频与口号，无任何可参与的早期发行。）, @newonpolsia（该号是 Polsia 平台的自动“新用户上线”公告机器人（近 50 万条推文），铺量推介各类小应用，本身不构成可参与的早期项目。）, @flarememecoins（独立的 Flare meme 币数据核查/链上追踪工具号，只说“不是投资建议”，无自有发行，属工具类而非打新。）, @EtchytheAlpaca（Etchy 发射台上的 ETCHY•THE•ALPACA Rune 已于 10 月上线并持续喊单冲市值，属已发币上线项目，不是可参与的极早期发行。）, @NoosProtocol（NOOS 主网已运行、代币已产出并多次调整排放，ACN 与 DEX 流动性都在动，属已发币上线项目，不符合极早期门槛。）, @Qsantabald（$QSANTA 已在 Starknet 发布合约并持续推广，属于已发币上线，不再是极早期可参与项目）, @medialane_io（Starknet 上的 NFT 市场与创作者发射台，已运营数月，属于基础设施或成熟产品，而非极早期打新）, @Frogtoshi_（Bitcoin Frogs 创作者个人号，只发闲聊内容，不属于项目官方打新账号）, @wheretogow（个人交易者账号，讨论 Elysium 上已存在的代币，非项目官号也无新发行）, @Etchy（香港视频娱乐创业者个人号，与 Etchy launchpad 无关，内容为生活与行业动态）, @rizzkola（个人 KOL 号，撰写 Sapling 等项目介绍与征文活动，非项目官方账号）, @MaestroBots（成熟多链交易机器人，本次为新交易产品上线，不属于极早期打新项目）, @Ansem（个人交易者账号，自述与 blknoiz06 无关，内容为喊单与观点，非项目官号）, @SKY_UPz（主机游戏内容创作者，发 TGA 与游戏新闻，与加密打新无关）, @DX_VAI_（Web3 KOL 号，为 TapeOut/$BEM 做推广内容，非项目方官号）, @anakintrading94（个人交易号，只点评已上线代币与撸毛心得，非任何项目官方号，无自身发行或参与入口。）, @stabledash（媒体访谈节目号，采访创始人为主，无自身代币或打新入口。）, @EMPEROR158519（自称加密分析师，仅作为 TapeOut 社区成员喊单 $BEM，非项目官方号。）, @cryptolution101（YouTuber/链上调查记者，做新闻与 $DOG 相关报道，无自有发行或打新入口。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R2808)：ufNext=1183, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['GO盘']
