# RESULT R3684

- 时间：2026-12-30 02:15 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 141（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 109.716 -> 109.713 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 5, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1345 -> 1395 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=46 nonNft=42 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=41)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=445, bytes=3054970)

## 新收录 (4 张)

- yearofmemes2027｜Meowzilla｜@YearOfMemes2027｜台子/Meme｜focus:false｜links.x=https://x.com/YearOfMemes2027｜项目自有官号与独立官网（meowzilla.site）齐全，账号 2026-12-21 新建、零推文、fwing=0，正处最早期且仍可参与，符合两条新收录门槛。
- stoicfleet｜STOIC｜@stoicfleet｜打新｜focus:false｜links.x=https://x.com/stoicfleet｜官号连发「$STOIC launches on @PerpsPadfun soon」等官宣预告，fol 43/tw 32 属极早期且尚可参与，无具体钟点不影响收录。
- inktardio｜Inktardio｜@inktardio｜打新｜focus:false｜links.x=https://x.com/inktardio｜Ink 链自有官号 NFT 项目，白名单免费 mint 仍在进行（12-30 官宣 24 小时后结束），fol 29/tw 17 极早期且可参与，符合两条门槛。
- memesonchainapp｜MOCH / MemesOnChain｜@MemesOnChainApp｜打新｜focus:false｜links.x=https://x.com/MemesOnChainApp｜极早期官方账号（2026-12 创建，tw=42、fol=52）已发预告：Zeagles NFT 将由 MOCH 铸造，mint coming、细节待定，无固定钟点仍需收录。

## 观察 / 拒绝

- watch (4): @luciaprotocol（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 代币尚未上线，PRE-TGE 空投 Season 1 正在进行（至 1 月中），封闭测试可申请，极早期且仍可参与。）, @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: DogeOS 上极早期发射台官方号（2026-11 创建，fol=65），官号宣布 chikyū 测试网全面开放，可创建和交易代币，尚未发币且仍可参与。）, @omniriskio（OmniRisk 为 AI 加密风险情报工具，账号较新（333 粉）且仍在更新，但全部是鲸鱼行为/流动性科普帖，无官号发布的产品上线、mint 或早期参与入口，故列 watch 待后续出现可参与动作再定。）, @ZeroScanNet（ZeroScan 是 LayerZero Zero 链的独立社区浏览器，非官方项目也非打新主体，当前仅做链上数据播报与 CSV/MCP 功能更新，无 mint 或早期参与机制，列 watch。）
- reject (26): @letsbuildmore（个人时政/科技评论号，7577 推、2019 年建号，通篇政治口水，无任何项目或打新线索。）, @krombet_ig（iGaming 行业评论/KOL 号，推文为赌场生态评述与既有平台 @LIQDcom 讨论，不是极早期新项目官号。）, @ryanxaler（《网上南宁》游戏已上线（7 天 4.3 万注册）并公开声明不发币、只在做天使轮融资，属游戏/已上线项目不收。）, @0xCorvusCorax（个人艺术家/degens 号（17117 推、2018 年建号），内容为 $INK 观点与行情随笔，非项目官号。）, @clonkapp（AI Agent 桌面/云产品号，功能已 available now 上线，无代币或打新线索，属基础设施/软件类不收。）, @TheDeep_xyz（Ink 上流动性质押/做市协议，4 月起已在运行、积分持续累积，属已上线老项目而非极早期打新。）, @OnzoreAI（具身智能 R&D 账号，0 推文、无官网、无代币或发射线索，不构成加密打新标的。）, @Treggs6（个人号（@Seedplex_io 成员，Austin），非项目官方账号，推文为行业评论与 Launch to Seed 宣传，不建卡。）, @UmbraPrivacy（隐私协议产品已上线稳定运行（3.6 万粉），官号只做产品介绍，无新盘、铸造或 whitelist 参与点。）, @amiasmg（QED 合伙人个人 VC 账号，推文为 fintech 与市场评论，不是项目官方推特。）, @OnChainGm（已上线运营的多链任务、水龙头与桥接聚合平台（2.8 万粉，2025 年开号），属成熟基础设施，非极早期新盘。）, @QEDInvestors（风投机构官方号，内容为金融科技投资观点与播客，不是可参与的打新项目。）, @Bakxys（LayerZero Labs CBO 个人账号，内容为公司业务宣传，不是可参与的极早期新项目官方账号。）, @LayerZero_Labs（LayerZero 官方公司账号，$ZRO 已上线并常态化回购，属成熟非早期项目，仅 2 条推文亦无新发行预告。）, @blakecduncan（Alchemy 工程师个人号，只聊智能账户、AI 代理与以太坊基建观点，并非项目官号，也没有任何打新或早期可参与动作。）, @LoopScale（Loopscale 已经是主网上长期运行的老牌借贷协议（3.6 万粉、1423 推），本轮只有 SMB 金库与 Hylo 暂停公告，属于已上线成熟项目，不是极早期打新。）, @HalseyHuth（Moonpay/PayBox 团队成员个人号，内容为 x402、MCP 与 AI 工具点评，并非项目官号，无打新动作。）, @PayBox（PayBox 已在 iOS/Android/桌面/网页全面上线并服务大量用户（4.5 万粉、1369 推），属于已发产品的成熟项目，本轮仅圣诞与宣传视频，不符合极早期且仍可参与的新收录两条。）, @kleffew94（Coinbase 前 AI GTM、x402 论文共同作者的个人号，仅发表代理交互与工具体验评论，非项目官号。）, @caleb_banister（LayerZero Labs 联合创始人个人号，推文只有零星玩梗与短链，属于个人号，不是可参与的打新项目。）, @arilitan（前 LayerZero COO 的个人号，仅两条旧帖（其中一条是企鹅智商玩笑），完全无项目发行或参与入口。）, @mboilyETH（Bitcoin 生成艺术家的个人号，DMT-CENT 1/1 拍卖已结束、#2 已开箱，属个人创作者与已发作品，不是可参与的极早期打新项目。）, @Arietoshi（个人艺术家账号，Ordskul 为既有 Ordinals 艺术作品更新，非极早期可参与新盘。）, @spinor_（个人 KOL 分析号，非项目官号；仅评论 Hyperliquid/Elysium 生态，无官方预告或可参与入口。）, @mynt_josh（个人创始人账号，讨论 $HERMES/$MONTRA 等二级配置，非新项目官号且无早期参与入口。）, @ALGO_BRO（Algorand 生态个人 KOL/资讯号，非项目官号，无新盘或早期参与入口。）
- 404/失效 (1): @marygooneratne
- 软债探测：{"canton": 200, "glaze": "err", "tokenworks": 200}
- 下一轮轮换 (R3685)：ufNext=1395, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['打新']
