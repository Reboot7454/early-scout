# RESULT R3406

- 时间：2026-12-24 02:58 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 141（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 115.694 -> 115.692 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 3030 -> 3080 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=88 nonNft=86 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=41)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=392, bytes=2933565)

## 新收录 (0 张)

- 无新增收录

## 观察 / 拒绝

- watch (2): @inkgoons（极早期免费 mint 定位但官号 0 推文、无任何预告内容，无法确认仍可参与。）, @InkcelsUnited（Ink 生态社区 meme 号，有视频预热但无 mint/预售/代币首发信息，暂列观察。）
- reject (32): @Wraithnodes（Robinhood 链上 NFT 项目，公开 mint 已于 12-23 结束，非仍可参与的极早期打新。）, @JotaJotaFly（个人 KOL/内容创作者账号，非项目官号。）, @BiaLos（个人 NFT 艺术家/KOL 账号，非项目官号。）, @Ox_pms（个人 NFT 玩家/KOL 账号，非项目官号。）, @InferaPad（Solana AI 推理工具/基础设施产品，非打新发射台或代币首发。）, @snappai_（体育赛事 AI 预测/博彩工具，非加密打新项目。）, @uncensoredlab（AI 聊天/研究工具产品，非加密打新项目。）, @autobrik（个人机器人研究者账号，非加密打新项目。）, @DAMM_Capital（阿根廷量化 DeFi 机构，ARGt 借贷与 RWA 已上线运作，非极早期可参与打新项目。）, @amiasmg（QED 投资人个人号，纯行业评论，非项目官方号。）, @ZKGraph（跨链发币协议已在 Solana/Starknet 上线且自身代币已发行，非极早期。）, @dailydotxyz（运营中的艺术策展平台（2023 年至今），仅托管艺术家 mint，非极早期项目。）, @nadoHQ（Kraken 团队背景的现货/永续交易所，已上线运营，非极早期。）, @grapegodcoin（Solana 上的单一 memecoin，已有 CA 并已发币交易，非极早期可参与发射台。）, @QEDInvestors（全球 fintech 风投机构官号，纯行业报告，非打新项目。）, @Testnetly（测试网导航/空投指南聚合工具，运营已久，本身非极早期打新项目。）, @tydroHQ（Aave 支持、Kraken 托管的 Ink 借贷协议，已达 10 亿美元规模，非极早期。）, @DenariaFinance（Arbitrum 上的永续合约 DEX，已上线并办交易赛事，非极早期，不属 Elysium 明确部署。）, @Bakxys（LayerZero Labs 高管个人号，非项目官号，无打新动作）, @Peplord（PulseChain 生态 KOL/行情号，非项目官号，无打新）, @LayerZero_Labs（LayerZero 官方号，已发币上线老项目，非极早期）, @CrusherHODL（PulseChain 生态 KOL 个人号，非项目官号）, @dr_pegger（PulseChain 生态 KOL 个人号，非项目官号）, @InkNameService（Ink 域名服务已上线运营一周，非极早期打新）, @blakecduncan（Alchemy 员工个人号，非项目官号）, @VexicanHexican（PulseChain/HEX 社区 KOL 个人号，非项目官号）, @DeFiTriggs（PulseChain 生态 KOL 个人号，非项目官号）, @yourfriendSOMMI（行情/宏观 KOL 个人号，非项目官号）, @LoopScale（订单簿式借贷协议已上线运行并持续发布产品更新，不属于极早期可参与的 mint/预售，也不在观察名单规则范围内。）, @HalseyHuth（个人账号（Moonpay/PayBox 成员、投资人），并非项目官方号，按规则个人号不收录。）, @PayBox（面向 AI 代理的钱包/支付产品已在 iOS、Android、桌面和 Web 端上线运行，产品与产品阶段均非极早期，且没有任何 mint 或预售的参与途径。）, @kleffew94（个人账号（x402 合著者，前 Coinbase/Replit），按规则个人号不收录；其内容也没有 mint 或预售信息。）
- 404/失效 (1): @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3407)：ufNext=3080, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['台子/Meme']
