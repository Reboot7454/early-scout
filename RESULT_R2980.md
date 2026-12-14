# RESULT R2980

- 时间：2026-12-15 04:55 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 146（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 5、Mentions 3 + 候选复核 62）
- GetXAPI: balance_total 23.28 -> 23.094 | spendUsdEst≈0.1440
- smartFollow: {"calls": 18, "newHits": 1, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 432 -> 482 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": false, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=76 nonNft=72 | keywordSentToDs=21 | nonKwSentToDs=10 (probed=62)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=1 | dsFallback=false
- docsSynced: true (candidates=378, bytes=2833248)

## 新收录 (2 张)

- velocefinance｜Veloce｜@VeloceFinance｜打新｜focus:false｜links.x=https://x.com/VeloceFinance｜官号仅2推、16粉，刚首发预告并公布 $VF 合约与官网，主打以太坊免许可做市金库，极早期可立即参与。
- tokenkickstarts｜TokenKickstarter｜@tokenkickstarts｜台子/Meme｜focus:false｜links.x=https://x.com/tokenkickstarts｜极早期多链发射台，已审计并更新白皮书，仍可参与，收录。

## 观察 / 拒绝

- watch (2): @useodall（账号 12-14 新建、仅3粉且 0 推文，只有官网与「智能体市场」简介，无任何官号预告，先观察。）, @Topj33t（创始人个人号推广已上线产品 ThePitApp（复制交易评分），仅提「评分榜 soon」，无代币或发射计划，暂列观察。）
- reject (27): @thematt_ross（媒体公司合作岗个人号，仅聊媒体、时尚与职场，无任何加密打新内容。）, @kokos_p0v（生活类个人号，推文为日常吐槽与交友内容，无项目或代币信息。）, @tsha444（thetasoftware 创始人个人号，仅有 1 条原创推文，无代币或打新信息。）, @shiv_arcanist（AI 代码信任层创业者的个人号，推文为技术评论与吐槽，无代币或发射预告。）, @richxphan（Takeover 创始人个人号，内容为 AI 视频与销售增长心得，无任何代币或发售计划。）, @SchoenfeldTeddy（The Sentience Company 幕僚长个人号，推广数字分身基准与产品，非加密打新或发射台。）, @0xcoconutt（RelayProtocol 商务岗个人号，推文为随笔与生活内容，无项目发射或代币预告。）, @bitflow（已上线成熟 Bitcoin DEX，非极早期新项目，不收录。）, @neutronium_xyz（Solana 链游极早期预热，但游戏类按规则不收录。）, @crypto_ninjas（加密新闻媒体号，非极早期项目官号，不收录。）, @CoinIntelOrg（Kaspa 行情分析号，非项目官号，不收录。）, @PinetSwap（已上线 DEX 且发币，Launchpad 仅预告，不收录。）, @GraniteBTC（已上线比特币借贷协议，非极早期打新，不收录。）, @Poorboyai（Base 上 AI Agent 项目，已发币并上线，不收录。）, @LayerZero_Labs（成熟 LayerZero 官方号，非极早期打新，不收录。）, @caleb_banister（LayerZero 联创个人号，非项目打新官号，不收录。）, @VelarBTC（2023年老项目，$VELAR已发币且PerpDEX遭攻击后在做善后与回购，非极早期新盘。）, @arilitan（个人号（前LayerZero COO、现投资人），无项目官号或打新预告。）, @one_bns（2023年已上线的Stacks身份项目，产品与名称交易已运行，非极早期。）, @amiasmg（QED合伙人个人号，内容为金融科技与AI观点，无项目新盘。）, @QEDInvestors（风投机构官号，内容为Fintech行业报告与IPO分析，非打新项目。）, @ArkadikoFinance（2021年已上线Stacks稳定币协议，USDA运行多年，属成熟老项目。）, @Bakxys（LayerZero Labs CBO个人号，多为ATLAS与合作转推，非新盘官号。）, @blakecduncan（Alchemy工程师个人号，讨论后量子签名与政策，无项目发行。）, @LoopScale（已上线Solana信贷协议，近期遭攻击与暂停金库，属成熟老项目。）, @HalseyHuth（Moonpay/Paybox成员个人号，内容为AI工具观点与转发，无新项目发行。）, @PayBox（PayBox 是已上线的 AI Agent 钱包和卡片产品（iOS、Android、桌面端、Web 均可用，关注者 4.5 万），既不属于极早期项目，官号也只发过“observing…”和文章链接，没有 mint、预售或发币预告，因此按已上线产品/基础设施排除。）
- 404/失效 (1): @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R2981)：ufNext=482, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['挖矿']
