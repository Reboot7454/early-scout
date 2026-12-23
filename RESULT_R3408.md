# RESULT R3408

- 时间：2026-12-24 03:57 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 144（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 115.666 -> 115.666 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 2, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 13 -> 63 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=87 nonNft=85 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=44)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=392, bytes=2933808)

## 新收录 (0 张)

- 无新增收录

## 观察 / 拒绝

- watch (4): @Ox_pms（名为 Pms protocol，但官号仅参与他人 NFT 铸造/抽奖与转发，未见自身项目公告，暂列观察。）, @ValloAmerica（个人创作者账号，正在推进 NFT Market 公共测试并预告 Base 新章节；属产品 Beta，暂未见代币/铸造机制，列观察。）, @bullstapp（Solana meme交易终端，官号仅展示产品功能，无发行/参与预告）, @InkNameService（这是 Ink 链原生域名服务，上线才一周，注册仍开放；但属于域名/身份基础设施，没有代币或 mint 钟点，暂列观察。）
- reject (30): @drdavecoin（BAYC 收藏者/个人 KOL 账号，内容为生活与 NFT 晒图，未见自身项目预告或可参与打新。）, @RahmatZ96879（大使/广告推广号，推文为 @superformxyz 等付费推广，非自身项目官号。）, @Zexo_hype（个人加密 KOL/创作者，内容为 TapeOut 社区、Bitget 活动与 MossAI 测试，非项目官号。）, @snappai_（AI 体育赛事预测/博彩导流产品，非加密打新项目，且账号主体为产品方非发行方。）, @uncensoredlab（AI 研究/聊天工具，近期集中发布功能，非加密项目，无代币或铸造预告。）, @autobrik（机器人研究者个人号，内容为 Mu Robotics/DeployBench 机器人基准，非加密项目。）, @nuvel_sh（账号 0 推文、无简介、无网站，无法确认项目或可参与信息。）, @bystevenr（交易员/KOL 个人号，内容为行情观点与交易收益，非项目官号，无发行/铸造预告。）, @DAMM_Capital（量化DeFi机构，已上线Morpho/Arbitrum业务，非极早期打新项目）, @amiasmg（QED投资人个人号，仅转推与行业评论，非项目官号）, @Testnetly（测试网聚合媒体/工具号，非项目官号，属基础设施媒体）, @ZKGraph（已发币上线（STRK/SOL跨链发射协议），非极早期）, @nadoHQ（Kraken团队背景的成熟交易所，已上线运营，非极早期）, @NeoVikingsCloud（云挖矿平台，已运营多年，属挖矿基础设施非极早期打新）, @QEDInvestors（老牌风投机构官号，非项目方，无打新信息）, @tydroHQ（已上线并达10亿美元规模的借贷市场，非极早期）, @xbyt_org（已发币并上线多链生态，属已上线老项目）, @DenariaFinance（Arbitrum 永续合约 DEX 已上线运营数月，只有交易活动，没有新的 mint 或预售，因此不属于极早期打新。）, @Bakxys（这是 LayerZero Labs 的 CBO Simon Baksys 的个人号，而且 LayerZero 早已发币，因此不属于项目官方新收录。）, @LayerZero_Labs（LayerZero Labs 是已发币的成熟基础设施公司；该账号到 2024 年才新建，仅 2 条推文，且都是 ZRO 增持公告，因此不属于极早期。）, @blakecduncan（这是 Alchemy 的区块链基础设施工程师个人号，只发表观点与行业评论，不是项目官方号。）, @LoopScale（Loopscale 是已上线运营的订单簿借贷协议，有 36k 关注和金库产品，属于较成熟项目，没有新的发行窗口。）, @HalseyHuth（这是 MoonPay/PayBox 员工、Superteam 巡游者的个人号，发布内容以观点和研究为主，不是项目官方号。）, @PayBox（PayBox 是已上线的 AI agent 钱包/卡片产品，iOS、Android、桌面均已可用，有 45k 关注，属于成熟产品，没有发行窗口。）, @kleffew94（这是 x402 共同作者、前 Coinbase AI GTM 的个人号，个人观点为主，不是项目官方号。）, @Auto_Router（AutoRouter 是 AI 模型路由/评测工具，虽在招募 100 个团队试点，但属通用 AI 基础设施，并非加密打新。）, @heypcbai（AI 硬件/PCB 设计平台，非链上项目，无代币、无 mint/预售/白名单线索。）, @caleb_banister（LayerZero 联创的个人号，推文为闲聊与转推，无项目预告或可参与入口。）, @arilitan（前 LayerZero COO 个人号，仅 2 条原创且为个人内容，无任何项目/预告。）, @OndoPerps（已上线运营的 Ondo 系永续合约平台，1499 条推文，非极早期且无 mint/预售。）
- 404/失效 (1): @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3409)：ufNext=63, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['Elysium']
