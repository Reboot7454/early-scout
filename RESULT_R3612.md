# RESULT R3612

- 时间：2026-12-28 12:45 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 145（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 111.942 -> 111.936 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 3, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 862 -> 912 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=50 nonNft=47 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=45)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=425, bytes=3017294)

## 新收录 (5 张)

- bertink｜BERTINK｜@Bertink_｜打新｜focus:false｜links.x=https://x.com/Bertink_｜极早期官号（仅2条推、27粉）预热 @inkonchain 上的 rubber chicken NFT，并已推出 $BERT lore coin，当前可参与。
- ompunks｜Onchain Maxi Punks｜@OMPunks｜打新｜focus:false｜links.x=https://x.com/OMPunks｜极早期官号（仅1条推、42粉），宣布在 @inkonchain 上发行 10K 全链上 punks，首条推文互动数已达两百次浏览。
- inkbratsclub｜INKBRATS｜@inkbratsclub｜打新｜focus:false｜links.x=https://x.com/inkbratsclub｜极早期官号（3条推、32粉）持续发布 INK 链 10K Brats 的图文预热，仍处在早期、可以参与。
- rushminestonk｜RUSHMINE｜@RushMineStonk｜挖矿｜focus:false｜links.x=https://x.com/RushMineStonk｜极早期挖矿类官号（9粉、3条推），宣布持有者可在虚拟世界中挖 Rush Blocks，赚取 $RUSH 并直达钱包，已公布合约地址。
- pelagicfyi｜Pelagic｜@Pelagicfyi｜Elysium 生态｜focus:false｜links.x=https://x.com/Pelagicfyi｜官号极早期（12-27 新建）并已部署 Elysium 链上免费 token 安全检查工具，可直接参与

## 观察 / 拒绝

- watch (1): @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: DogeOS 生态模块化发射台，测试网已全开放可发币交易，仍处于极早期可参与阶段）
- reject (28): @vellbright（Solana 上已正式开放、可直接游玩的网页 RPG 游戏，属于游戏类，硬排除。）, @aerholdgame（3D 浮岛城市建造游戏，虽有 USDT 抢购位与 AERH 活动，但主体仍是游戏，按规则硬排除。）, @colonythegame（Solana 资源交易策略游戏，已开放预赛季并可铸造星球，属于游戏类硬排除。）, @1206Devisjim（个人生活与足球内容账号，与加密打新无关。）, @orc_id_hq（WebGPU MMORPG 游戏及游戏基础设施账号，属于游戏类，硬排除。）, @ace（数码摄影器材评测个人 KOL 账号，非加密打新项目。）, @amiasmg（QED 投资人个人号，非项目官号，无打新预告）, @satflow（已上线成熟 Ordinals 交易平台，发过 QBT 领取，非极早期）, @perceptroncloud（已上线 AI 推理云并出现代币地址，非极早期打新）, @QEDInvestors（老牌 VC 机构官号，无任何打新/发行信息）, @ord_net（已上线成熟 Ordinals 聚合市场，非极早期）, @Bakxys（LayerZero Labs CBO 个人号，非项目官网，无新打新）, @Ordinal_io（2023 年创建的老牌 Ordinals 交易平台，已长期运营）, @LayerZero_Labs（LayerZero Labs 官方号，ZRO 已上线，属成熟项目）, @trygamma（2021 年成立的成熟 Bitcoin 创作者发行/交易平台，粉丝 4.4 万、推文近 2 万，并非极早期新项目。）, @612ceros（它是 Binance、OKX 等交易所的推广 KOL，内容为 BTC/ETH 行情分析，并非项目官号。）, @blakecduncan（Alchemy 区块链基础设施工程师的个人号，讨论 AI agent 与以太坊，并非项目官号。）, @LoopScale（Loopscale 是 2021 年成立的 Solana 借贷协议，已有成熟产品和多个市场在运营，并非极早期打新项目。）, @HalseyHuth（个人号（PayBox/Moonpay 生态），讨论 AI/agent 生态与 x402，并非独立新项目官号。）, @PayBox（PayBox 是 2024 年成立的 AI agent 钱包产品，粉丝 4.5 万且已有成熟产品与生态合作，并非极早期。）, @kleffew94（个人号，x402 合作者，内容为 AI/agent 讨论，并非项目官号。）, @caleb_banister（LayerZero Labs 联合创始人个人号，LayerZero 已成熟，因此并非新项目官号。）, @arilitan（LayerZero Labs 前 COO 个人号，推文零散，并非项目官号。）, @extendedapp（Extended 是永续合约 DEX，已有 XTEN 代币、空投签署与回购销毁，属于已发币上线的成熟项目，并非极早期。）, @omniriskio（AI 加密风险情报工具，账号已长期运营，推文全是行情/鲸鱼行为感悟，无 mint、预售、白名单或任何早期参与入口，不属极早期打新项目。）, @Hyperliq（空简介、零内容、仅 6 粉且 2024 年创建，名称仿 Hyperliquid，无官网、无官号预告、无参与入口，疑似蹭名假号。）, @lifofifo（◉RD(ord.net) 主理人个人号，属成熟比特币 Ordinals 平台，推特过万、项目早已上线并持续发拍卖/功能更新，非极早期新盘，且为个人号。）, @CreatorBitcoin（2023 年即存在的 Ordinals 相关账号，持续推广需私信索取权限的「Ordinal app」，属已成型产品的推广/个人运营号，无新 mint、预售或可公开参与的早期窗口。）
- 404/失效 (3): @Lift, @https, @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3613)：ufNext=912, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['GO盘']
