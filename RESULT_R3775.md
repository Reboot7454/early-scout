# RESULT R3775

- 时间：2027-01-01 00:01 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 143（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 108.342 -> 108.328 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 1, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2778 -> 2828 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=41 nonNft=34 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=43)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=403, bytes=3010846)

## 新收录 (2 张)

- wedlockink｜Wedlock｜@wedlockink｜打新｜focus:false｜links.x=https://x.com/wedlockink｜项目官号极早期（fwing=5、tw=6），已官网+合约在 Ink 上线，链上 mint 仍可参与。
- vouchpad-ink｜Vouchpad｜@vouchpad_ink｜台子/Meme｜focus:false｜links.x=https://x.com/vouchpad_ink｜极早期 X Layer 代币发射台官号（仅 3 条推、fwing 8），已开放测试网发射日，仍可参与。

## 观察 / 拒绝

- watch (1): @swarmiumio（命中基础设施/Marketplace 规则兜底转 watch | DS原判: Elysium测试网AI agent swarm基础设施，官号已上线console与SDK，极早期可参与）
- reject (31): @KarstenPalmer（17 岁 AI 工程师个人号，只发 AI 模型/公司技术分享，无任何代币或打新动作。）, @azgog（创始人/KOL 个人号，预告的是 @sneaky_sharks、@stonedchiclets 等项目，非项目自身官号。）, @ZORI4354（Normies NFT 生态内的 agent 人格号，叙事与 $PIXEL 分成均属既有项目，非新发射。）, @saputraaaa1q（漏洞赏金信息搬运个人号，与打新发射无关。）, @L2Grim（$L2G 已于 12-31 23:01 上线并销毁全部供应，属已发币上线项目。）, @vincentphed（L2Grim 创始人的个人号，项目代币已上线，非项目官号。）, @thegreatfujin（NFT 抽奖 KOL 个人号，只做多项目 GTD 白名单转发，非项目官号。）, @stub60rn（IThinkItsArt 社区粉丝个人号，只做节日抽奖与日常互动。）, @iamsword_（多个项目的 CM 个人号，内容为 NFT 社区评论与转发白名单。）, @Treggs6（个人号，仅评论Launch to Seed，无自身项目官号预告）, @StarknetBro（社区meme/内容号，无项目官号预告）, @luciaprotocol（已发币$LCI并开启Season1空投，TGE Q1 2027，非极早期）, @bestinslotxyz（BRC20/BISDEX老牌基础设施，非极早期）, @StarkMoustache（$STACHE已上线交易82天，老meme非极早期）, @caissonone（X Layer发射台已上线运营，83个代币已发，非极早期）, @DohmFinance（Alkanes Bitcoin储备协议，Bonding已结束，主网待上线，非极早期可参与）, @BOCCHI_GDL（日本偶像团体官号，与加密打新无关）, @Ducatstable（Ducat主网已上线并已发UNIT/DUCAT，非极早期）, @pium__official（日本实体服饰品牌官号，与加密打新无关。）, @MynerBtcMine（代币 MBTC 已在 Solana/Raydium 上线交易，属已发币项目且为营销喊单式推广。）, @ResatoshiRST（PoW 币 RST 已主网运行并在 3 家交易所交易、多平台收录，属已上线老项目。）, @GleyoApp（Zcash 社区任务/增长平台，已在运营但无 mint、预售或代币发行事件。）, @noir_wallet（Yzi Labs 背书的隐私钱包，产品已成熟迭代，属钱包基础设施而非打新。）, @ZingoLabs（2023 年起的成熟 Zcash 钱包团队，持续版本升级，非极早期打新项目。）, @vizorwallet（已上线的 Zcash 钱包应用，持续功能更新，无 mint/预售或代币发行。）, @ZcashCommGrants（Zcash 社区资助委员会治理账号，属基金会治理机构，非打新项目。）, @StarknetDegenz（$DEGENZ 社区币早已上线运行，属已发币老项目且官号多为搬运。）, @RGBAssociation（RGB 协议官方协会属标准/机构沟通号，只发漏洞赏金与圆桌论坛，无代币或首发预告，不可参与打新。）, @ZecHub（Zcash 开源教育中心，2022 年老号，内容为钱包目录、生态周报与教程，无 mint/预售等早期参与入口。）, @EMPEROR158519（bio 自称 Crypto Analysts，属 TapeOut 社区 KOL/个人号，内容为推广他人既有项目与宣传片，非新项目官号。）, @Fantoumi（2020 年老牌 Doge 艺术家个人号，$SHIBU 代币已上线，仅提「正在 DogeOS 上构建 Shibu World」，无官方 mint/预售或早期参与入口。）
- 404/失效 (0): 无
- 软债探测：{"canton": "err", "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3776)：ufNext=2828, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['挖矿']
