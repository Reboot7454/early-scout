# RESULT R2784

- 时间：2026-12-11 02:07 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 138（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 2、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 5、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 17.435 -> 17.298 | spendUsdEst≈0.1360
- smartFollow: {"calls": 18, "newHits": 11, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 3100 -> 33 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=40 nonNft=33 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=45)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=446, bytes=3486250)

## 新收录 (1 张)

- sia-kazi｜bloomagik｜@sia_kazi｜台子/Meme｜focus:false｜links.x=https://x.com/sia_kazi｜创始人官号明确预告 bloomagik「Launching soon」，极早期可参与

## 观察 / 拒绝

- watch (3): @0x_mcfly（lotbook 为开发者工具，无代币发行预告）, @hapecorp（Discord alpha-1 捕获但官号零推文，无任何预告）, @STRKFUNapp（极早期 Starknet-on-Solana 打新台子（39 粉），产品已上线但无代币发行预告，列观察）
- reject (30): @TheTakenUser（个人分析师号，无项目发行预告）, @chuck_hl（Dexari/Markets 已上线产品，非极早期打新）, @ryanyoon_eth（研究分析师个人号，无项目发行）, @SrikarVaradaraj（AI 哲学观点号，无打新预告）, @MattyIceCO（Glass Markets 评论号，无发行预告）, @ryanbozarth（Dakota 稳定币基础设施已运营，非极早期）, @awettermann（交易观点个人号，无项目发行）, @MaestroBots（产品已上线运营（Maestro One/Pro 已 live），属于成熟交易工具，不是极早期打新对象。）, @wearejpegfrens（已存在的老 NFT 收藏在做二级燃烧拍卖，不是极早期新盘或 mint。）, @caleb_banister（LayerZero 联合创始人个人号，发帖为日常闲聊，无项目打新信息。）, @HollowedNFT（项目已官宣售罄，转入二级市场，无仍可参与的一级窗口。）, @arilitan（个人号（前 LayerZero COO），近期无自有项目预告，不构成打新线索。）, @Quotrons404（ERC-404 系列已在 Ink 上线并持续成交／跑积分活动，不是极早期可参与新盘。）, @Nodemonkes（2023 年老 Ordinals 10k 项目，早已完成发行，不属于极早期。）, @amiasmg（QED 合伙人个人号，内容为行业观察，无项目发行信息。）, @QEDInvestors（风投机构官号，发布行业报告与活动，不发币也无打新窗口。）, @Bakxys（LayerZero CBO 个人号，ATLAS 已上线，无早期参与窗口。）, @LayerZero_Labs（LayerZero 官方成熟项目，ZRO 已发币，非极早期新打新。）, @blakecduncan（个人开发者账号，非项目官号，无新打新信号。）, @LoopScale（Loopscale 已上线借贷协议，非极早期打新。）, @HalseyHuth（个人账号，非 PayBox 官号，无新打新信号。）, @PayBox（PayBox 已上线 AI 钱包产品，非极早期打新。）, @ryanzarick（LayerZero CTO 个人号，非新项目官号。）, @CieloFinance（Cielo 交易终端已上线，非极早期打新。）, @OrdDropz（Ord-Dropz 为已运营 Ordinals 发射台，非极早期。）, @SteakhouseFi（Steakhouse 成熟 DeFi 资管，非极早期打新。）, @reservoir_xyz（Reservoir 收益金库已上线，非极早期打新。）, @leandirectory（Lean 证明开发工具已上线 0.6.0，属基础设施非打新，无代币发行预告）, @Izero_313（Tapeout 社区管理员个人向账号，非项目官号打新，内容以社区/视频为主）, @fair_vc（Fair 多智能体基金代币合约已部署并公布 CA，属已发币上线，非极早期打新）
- 404/失效 (1): @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R2785)：ufNext=33, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['打新']
