# RESULT R3606

- 时间：2026-12-28 09:46 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 156（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 112.099 -> 112.099 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 562 -> 612 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=61 nonNft=59 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=56)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=422, bytes=3012140)

## 新收录 (3 张)

- kinkoninkcom｜KINK ON INK｜@kinkoninkcom｜打新｜focus:false｜links.x=https://x.com/kinkoninkcom｜官号极早期（36 粉、3 推文），自发布 KINK ERC-404 系列在 Ink 上的首发预告，虽无具体钟点仍收录。
- myhooddna｜Hood DNA｜@MyHoodDNA｜打新｜focus:false｜links.x=https://x.com/MyHoodDNA｜官号极早期（76 粉、33 推文），自发布 Robinhood 链免费 mint 预告且 GTD 申请开放，仍可参与，无钟点也收录。
- rewiredpenguins｜REWIRED PENGUINS｜@REWIREDPENGUINS｜打新｜focus:false｜links.x=https://x.com/REWIREDPENGUINS｜官号极早期（13 粉、2 推文），发视频预热并自发布 $REWIRED 与 NFT 合集 dropping soon 路线，仍属可参与早期预告，收录。

## 观察 / 拒绝

- watch (3): @cc0_mon（已有持有人基础的成熟系列（2026-02 起），本轮为对持有人的免费 1:1 claim，非极早期首发，放观察。）, @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 官号极早期（2026-11 建号、tw=87、fol=63），DogeOS 上模块化代币发射台 testnet 全开可创建/交易，符合官号+仍可参与两条收录，无具体钟点不妨碍建卡。）, @OfficialAINFT（官号0推文、无官网、bio 仅「AINFT」，未自己说过任何 mint/预售/白名单，仅被 @AINFTcom 提及，按规则列观察不建卡。）
- reject (28): @saltkingdoms（自主战略游戏项目，已上 devnet 并有公开 playtest，属于游戏类，非代币/NFT 首发。）, @valhist（2021 年老账号、4.3 万推文的个人 KOL 号，内容为抽奖与闲聊，非项目官号打新。）, @Seawin_eth（个人研究/KOL 号，推文为点评他人项目（含 5 年前免费 mint），非自有项目官号。）, @BaseBario（2024 年已建立的 Bario 生态项目（Bario Punks、bariOS），无新 mint/首发窗口。）, @panik_eth（个人创始人号，主要为内容创作与他人项目（KINK ON INK）宣传，非自有打新官号。）, @dealignai（个人 AI 研究者号，内容为模型评测与 LyberAI 相关，与加密打新无关。）, @amiasmg（QED Investors 合伙人个人号，谈 fintech/AI 投资观点，非项目方且无打新信息。）, @satflow（2023 年创建的成熟 Bitcoin Ordinals 交易市场，已上线并有借贷业务，非极早期打新。）, @QEDInvestors（全球 fintech 风投机构官方号，发布行业报告与观点，非打新项目。）, @ord_net（已上线活跃运营的 Ordinals 全链上市场/hub，有拍卖与成交数据，非极早期打新。）, @Bakxys（LayerZero Labs CBO 个人高管号，宣传 ATLAS 上线与合作，非项目官方打新账号。）, @Ordinal_io（2023 年创建的 Ordinals 收藏/交易平台，已上线且最近推文停在 8 月，非极早期。）, @superalesha（个人技术/创作者号（llm.asm 作者），内容为本地 AI 模型与浏览器演示，非打新项目。）, @LayerZero_Labs（LayerZero Labs 官方公告号，$ZRO 早已发行上线，属成熟项目，非极早期打新。）, @trygamma（2021 年创建的 Bitcoin 创作者发射台/市场（Trust Machines 旗下），成熟老项目。）, @612ceros（该账号是比特币行情分析KOL（币安、OKX等平台的联盟KOL），不属于项目方，也没有打新或铸造预告。）, @blakecduncan（该账号是Alchemy工程师的个人号，讨论智能账户和AI代理，没有项目官方发布或打新信息。）, @LoopScale（Loopscale是已在Solana上线并运行成熟的借贷协议（SMB Vault等），不属于早期可参与的发行项目。）, @HalseyHuth（该账号是MoonPay和PayBox的个人账号，以评论和转发x402及AI话题为主，不是项目官号。）, @PayBox（PayBox已经是正式上线的AI代理钱包产品（可在iOS、Android、桌面端和Web端使用），没有早期铸造或预售活动。）, @kleffew94（该账号是x402作者的私人账号，内容为AI与协议观点，没有项目官方预告。）, @caleb_banister（该账号是LayerZero联合创始人的个人账号，以短回复和转推为主，没有项目发布会。）, @arilitan（该账号是LayerZero前COO和The Athletic前CPO的个人账号，长期不活跃，没有打新信息。）, @extendedapp（Extended已经是上线运营的永续合约DEX，$XTEN已发行并进行回购销毁，不属于早期可参与的发行项目。）, @omniriskio（该账号是AI加密风险情报内容账号，推文都是观点或分析文案，没有代币、铸造或参与入口。）, @TapeO（账号15年仅1条「...」无内容推文，无官网、无项目定位、无任何 mint/上线预告，也无视频/图片预热，无法确认为打新项目。）, @lifofifo（个人号，主体是已上线的 Bitcoin Ordinals 交易市场 ◉RD(ord.net)，仅宣传荷兰拍卖/挂单功能，非极早期可参与 mint 项目。）, @CreatorBitcoin（ordinal.io 创始人个人号，时间线均为推销已上线 Ordinal app（DM 开权限）与老合集展示，无新 mint/白名单预告。）
- 404/失效 (2): @marygooneratne, @paperstrateg
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3607)：ufNext=612, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['台子/Meme']
