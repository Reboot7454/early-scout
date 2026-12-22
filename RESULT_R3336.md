# RESULT R3336

- 时间：2026-12-22 15:31 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 105（SmartFollow 17、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 2、五核心栏 KW 0、Mentions 1 + 候选复核 62）
- GetXAPI: balance_total 118.609 -> 118.497 | spendUsdEst≈0.1030
- smartFollow: {"calls": 17, "newHits": 1, "errors": 1}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2647 -> 2697 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": false, "DogeEVM": false, "BTC": false, "Starknet": false, "kwCore_打新": false, "kwCore_挖矿": false, "kwCore_台子/Meme": false, "kwCore_CAS20": false, "kwCore_GO盘": false, "kwCore_Elysium": false}
- keywordPromoted=27 nonNft=27 | keywordSentToDs=21 | nonKwSentToDs=10 (probed=48)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=1 | dsFallback=false
- docsSynced: true (candidates=353, bytes=2870237)

## 新收录 (0 张)

- 无新增收录

## 观察 / 拒绝

- watch (2): @kitto_fi（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 极早期官号(tw=10)发布预告视频并称 Coming soon，官网已上线可参与）, @XMAQUINA（官方号，但 RCM Series 01 属合规证券票据发行（需合格投资者审核，美英等受限），非代币打新或预售，先观察。）
- reject (29): @BhushitAgarwal（Circle 员工个人号，非项目官号，无打新预告）, @clickdottrade（已上线运营的 perp/预测交易平台，非极早期打新）, @PrimalApesRH（NFT 已上线 OpenSea 并有二级市场，非极早期打新）, @SAFEMARSMISSION（已发币并在 DexScreener 上线，属已上线 meme）, @meowi_org（已发币 $MEOWI 并有 ATH 行情，属已上线 meme）, @banthropicz（已发币并在 DexScreener 上线，属已上线 meme）, @hie_crypto（个人 KOL 号，讨论已上线 meme $総，非项目官号）, @mancomeme（几乎无原创内容(仅1条)，无项目预告信息）, @SOUCATnnws（粉丝账号，讨论已上线 meme $総，非项目官号）, @perptools（DEXTools 官方永续 DEX，已上线成熟运营（Season2 积分、$TOOLS 上币申请），属老项目非极早期打新。）, @LayerZero_Labs（LayerZero 官方机构号，$ZRO 早已上线，最新仅为财库增持公告，无早期参与机会。）, @caleb_banister（LayerZero 联合创始人个人号，推文为日常闲聊，非项目官号、无新发行预告。）, @arilitan（个人号（前 LayerZero COO），几乎全为转推，无项目官号或早期发行信息。）, @amiasmg（QED 风投合伙人个人号，内容为金融科技与 AI 观点，非项目官号。）, @QEDInvestors（风投机构官号，内容为 fintech 行业研报与播客，非打新/发射台类主体。）, @Bakxys（LayerZero CBO 个人号，提及 ATLAS 已正式上线，属已发布产品非极早期可参与项目。）, @blakecduncan（Alchemy 工程师个人号，讨论以太坊升级与 AI 工具，基础设施/个人号均不收。）, @LoopScale（Solana 链上信用/借贷协议，已上线多金库与真实 TVL、有风控事件记录，属成熟项目非极早期。）, @HalseyHuth（个人号（Moonpay/PayBox 建设者、生态 scout），内容为行业评论与招人推荐，不收。）, @PayBox（AI Agent 钱包/支付产品已全端上线，属成熟产品，无代币发行或预售，不属极早期可参与打新。）, @omniriskio（仅输出行情/链上风险分析帖，无官网与产品，也无任何 mint/预售预告。）, @ryanzarick（LayerZero 联创个人号，$ZRO 与 ATLAS 均已上线，个人账号不收录。）, @SteakhouseFi（2022 年起运营的机构级金库/信贷策展平台，无代币发行或预售，属老项目。）, @reservoir_xyz（收益金库产品已运行数月（Agua TVL 超 20m），属已上线运营项目，无新发行。）, @arifnasrin48（TapeOut 生态社区成员个人号，非项目官号，且 $BEM 已发币上线。）, @momomo10246（TapeOut 生态持币者/KOL 个人号，非项目官号，$BEM 已发币上线。）, @BitGoldKnight（个人长文博主，仅评论 TapeOut/$BEM，非项目官号且代币已上线。）, @xlayer（0 条推文、无简介、58 粉丝且为 2014 年注册号，无法确认是项目官号。）, @zh（个人软件工程师号，仅发开源钱包工具与AI/LLM教程，无项目官号预告或可参与的mint/预售。）
- 404/失效 (2): @marygooneratne, @sparkdotfi
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3337)：ufNext=2697, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['台子/Meme']
