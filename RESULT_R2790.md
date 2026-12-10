# RESULT R2790

- 时间：2026-12-11 04:37 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 141（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 16.913 -> 16.773 | spendUsdEst≈0.1390
- smartFollow: {"calls": 18, "newHits": 11, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 283 -> 333 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=64 nonNft=59 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=46)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=430, bytes=3398425)

## 新收录 (3 张)

- keisan-crypto｜Portals｜@Keisan_Crypto｜台子/Meme｜focus:false｜links.x=https://x.com/Keisan_Crypto｜官号 12-11 宣布将推出 Portals（Hyperliquid HIP-4 部署器），刚出 stealth 属极早期且仍可参与。
- guru-hl｜Portals｜@guru__hl｜台子/Meme｜focus:false｜links.x=https://x.com/guru__hl｜联合创始人号同日官宣出 stealth 做 Portals（Hyperliquid HIP-4 部署器），极早期可参与。
- stealthos-xyz｜StealthOS｜@StealthOS_xyz｜DogeEVM｜focus:false｜links.x=https://x.com/StealthOS_xyz｜官号自宣“quantum-ready private swaps soon on DogeOS”等多次 soon 预告，属极早期且尚未开盘，按规则收录。

## 观察 / 拒绝

- watch (1): @undrvalued（关注仅 42、零推文，仅简介挂 fomo.family 推荐链接，官号未发任何预告，暂列观察。）
- reject (30): @handotdev（Mintlify 已上线成熟产品发布，非加密极早期打新项目。）, @shubgaur（个人号分享 Grok Bot 使用心得，无自有项目预告。）, @johnbai（Grok Bot 设计师个人号，属产品团队日常，非打新。）, @saurinx（个人号仅发「Big things :)」等模糊内容，无具体项目与参与入口。）, @PoShenLoh（数学教授个人号，教育与公益内容，与加密打新无关。）, @lvvpumpy（Meme 交易 KOL 个人号，无自有项目或官号预告。）, @0xTheEye（交易喊单个人号，仅提及他人代币，无自有项目官宣。）, @LayerZero_Labs（LayerZero 官方企业号，ZRO 早已上线且为成熟跨链基础设施，不属于极早期可参与项目。）, @wearejpegfrens（JPEG Frens 系列早已上线并在 OpenSea 二级流通，本轮只是 Grail 销毁拍卖，不属于极早期新盘。）, @generalmatter（美国铀浓缩实体公司，与加密打新无关。）, @AFSAFETY（美国空军安全中心官方政府账号，非加密项目。）, @HollowedNFT（Hollowed 已 mint 完并售罄，现仅在 OpenSea 二级交易，非极早期。）, @PathRobotics（工业焊接机器人公司，非加密项目。）, @caleb_banister（LayerZero 联合创始人个人账号，属个人号，不收。）, @Quotrons404（ERC-404 合集早已上线并持续二级成交，当前只是积分活动，非极早期新盘。）, @arilitan（前 LayerZero COO 的个人账号，属个人号，且无新发行信息。）, @amiasmg（这是 QED 合伙人的个人号，内容全是金融科技评论和播客，既没有项目发行，也没有可参与的入口。）, @QEDInvestors（这是老牌 fintech 风投机构的官方号，只发行业报告与活动，已成立多年，也没有加密发行计划。）, @Bakxys（他是 LayerZero 的 CBO 个人号；ATLAS 已经上线，属于成熟基础设施，不是极早期可参与的打新。）, @blakecduncan（他是 Alchemy 工程师的个人号，只讨论后量子密码与监管，没有项目发行。）, @DeVinci__Bot（它是 Elysium/Robinhood 链上的机器人喊单服务，已经上线运行，不是可参与的一级打新项目。）, @LoopScale（Solana 上的订单簿借贷协议，已经运营多时，还遭遇过攻击，属于成熟项目，不是极早期。）, @HalseyHuth（他是 PayBox/Moonpay 团队成员的个人号，内容是 AI agent 资讯，不是项目发行号。）, @PayBox（AI agent 钱包已上架 iOS/Android/桌面多端并持续接入合作方，属于成熟产品，没有代币发行线索。）, @flarememecoins（它是 Flare 链上的 meme 币查询与数据监控号，既不是发射台，也不涉及代币首发。）, @omniriskio（它是风险情报分析号，推文全是泛泛的行情哲理，官网缺失，既没有产品发布，也没有参与入口，属于基础设施/媒体类。）, @crossfundxyz（官方账号虽仍在更新，但 $CFPX 代币已在 Robinhood Chain 上线并流通，产品与代币均不属极早期，不符合新收录门槛。）, @ryanzarick（LayerZero 联合创始人兼 CTO 的个人账号，只发布技术观点，不是项目官方发行号，而且 LayerZero、Zero 早已上线。）, @xmaquina（XMAQUINA 已是运作中的机器人资产 DAO，RCM Notes 属于受限地区证券化产品，且并非面向散户的极早期打新，不符合收录条件。）, @artificiallyinu（$AI 已在 Robinhood Chain 上线交易，官方账号以追踪 NVDA 财报等运营内容为主，属于已发币项目，不是极早期可参与发行。）
- 404/失效 (1): @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R2791)：ufNext=333, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['挖矿']
