# RESULT R3412

- 时间：2026-12-24 05:58 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 147（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 115.614 -> 115.612 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 213 -> 263 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=90 nonNft=88 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=47)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=389, bytes=2931227)

## 新收录 (3 张)

- unzip-zero｜Unzip｜@unzip_zero｜台子/Meme｜focus:false｜links.x=https://x.com/unzip_zero｜Zcash 生态极早期发射台，官号 12-23 新建、仅 5 条推文并自曝下一版功能，仍可参与，按台子收录。
- skyliquidx｜skyLiquid｜@skyliquidx｜Elysium 生态｜focus:false｜links.x=https://x.com/skyliquidx｜官号极早期（121 粉、21 条推文）且明确宣布在 Elysium 上部署 p2p 期权协议，符合 Elysium 生态收录条件。
- jynxlab｜JynxLab｜@jynxlab｜台子/Meme｜focus:false｜links.x=https://x.com/jynxlab｜官号创建仅6天、37粉/0关注，仍在扩线搭 AI agent 发射台与链上 fee vault 基建，属极早期可参与台子，按官号自述予以收录。

## 观察 / 拒绝

- watch (0): 无
- reject (31): @ValloAmerica（个人创作者，NFT 市场工具已公测上线，非极早期打新项目。）, @cryptonft00（NFT 收藏/评论类 KOL，无自有项目或打新预告。）, @AbyssOfGains（链游项目，按规则游戏类不收。）, @spacejellycoin（$JELLY 已上线并完成 DEX 付费，非极早期。）, @flowstated（个人产品设计者，AI 工具类，非加密打新项目。）, @Madcrypto28（NFT 艺术家个人号，无新项目或打新预告。）, @MetaSamii（RollerCoin 推广 KOL，带推荐链接，非项目官号。）, @ApuSabiha（Web3 内容创作者，含广告推广，非项目官号。）, @Rich_Salt（个人号，仅转推与零散 meme 提及，无项目官号预告。）, @RyuStudioHQ（Web3 游戏工作室，游戏类不收，且无打新预告。）, @obscuravpn（隐私 VPN 服务商，2023 年起运营、粉丝近 2 万，无代币或打新预告，非极早期项目。）, @amiasmg（QED Investors 合伙人个人号，属 VC 个人而非项目官方账号。）, @Testnetly（测试网信息聚合站/媒体号，2021 年起运营，属资讯工具号而非项目官号。）, @nadoHQ（Kraken 团队永续合约 DEX，已主网上线并大规模运营（3.3 万粉），属成熟项目。）, @retoswap（Monero P2P 多签 DEX，2024 年起已上线运行，属老项目基础设施。）, @QEDInvestors（老牌 fintech 风投机构官号，无打新或发行预告，非可参与机会。）, @tydroHQ（Aave 驱动的借贷市场，TVL 已达十亿美元并接入 Kraken Pro，属成熟项目。）, @mailcow_email（开源邮件服务器项目，十年老项目，与加密打新无关。）, @BUNO_SOL（官号已确认 $BUNO 于 Solana 上线并推进至 bonding curve 80%、已上 DEXTools，属已发币上线，非极早期仍可参与的新盘。）, @Bakxys（LayerZero Labs CBO 个人号，内容为 ATLAS 上线与 ZRO/公司观点，老项目个人号不收。）, @LayerZero_Labs（LayerZero 官方号但 ZRO 早已上线、内容为自购1千万美元 ZRO 的财务公告，属老项目。）, @QANplatform（2019 年成立的抗量子 L1 老项目，当前是主网代码审计与 TestNet 维护，无新盘可参与。）, @blakecduncan（Alchemy 工程师个人号，讨论智能账户/post-quantum 等基础设施话题，无项目官号或新盘。）, @vultisig（MPC 多签钱包产品官号，2.9 万粉且已成熟运营，属基础设施老项目不收。）, @LoopScale（Solana 上已运营的订单簿借贷协议，3.6 万粉，本轮内容为上线 SMB 金库与暂停 Hylo 金库，属老项目。）, @zodl_app（Zcash 官方系手机钱包（2.2 万粉、已上架商店），内容为版本发布与迁池指引，属基础设施老项目。）, @HalseyHuth（Moonpay/PayBox 在职人员的个人号，发 x402、模型工具等观点，非项目官号亦无新盘。）, @PayBox（定位是 AI Agent 钱包/支付基础设施，产品已在 iOS/Android/Web 上线，没有打新、预售或早期参与窗口，属于已上线的基础设施，而不是极早期打新。）, @ZKGraph（代币已在 Solana 和 Starknet 上线，官网推文也说明协议已在运营；此外，推文提到 8.13% 的总供应量已锁仓。这属于已发币上线项目，不符合极早期条件。）, @kleffew94（这是个人账号，不是项目官方账号；内容主要是 x402 科普、AI 工具和行业观点，没有需要参与的打新或预售窗口。）, @caleb_banister（这是 LayerZero 联合创始人的个人账号，推文只涉及日常闲聊和偶发的评论，没有新项目，也没有可参与的早期窗口。）
- 404/失效 (1): @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3413)：ufNext=263, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['GO盘']
