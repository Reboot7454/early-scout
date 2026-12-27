# RESULT R3578

- 时间：2026-12-27 19:46 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 155（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 112.721 -> 112.718 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 1, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2279 -> 2329 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=56 nonNft=54 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=55)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=401, bytes=2979161)

## 新收录 (4 张)

- hoodfuji｜HoodFuji｜@hoodfuji｜打新｜focus:false｜links.x=https://x.com/hoodfuji｜官号自宣 Robinhood Chain 上 2222 枚免费 mint NFT，仍开放 GTD 名单属极早期可参与（无具体钟点不构成不收录理由，依 ADMISSION_RULE）。
- myomyonft｜Myomyo INK｜@myomyonft｜打新｜focus:false｜links.x=https://x.com/myomyonft｜官号自宣 Ink 上 3333 枚手绘互动 NFT 免费 mint，WL 表单已开放属极早期仍可参与（依 ADMISSION_RULE）。
- pq20-xlayer｜PQ-20｜@pq20_xlayer｜打新｜focus:false｜links.x=https://x.com/pq20_xlayer｜X Layer 抗量子铭文协议，Free Mint 已开铸，极早期可参与
- cusp-app｜Cusp Trade｜@Cusp_app｜台子/Meme｜focus:false｜links.x=https://x.com/Cusp_app｜极早期 X Layer 生态 Telegram 群内一键发币台子，官号已公布产品入口与推荐机制，仍可注册参与。

## 观察 / 拒绝

- watch (2): @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: DogeOS 生态极早期发射台，testnet 已开放可参与，官号活跃）, @Primamarkets（Solana 信息市场极早期，但官号 0 推文无任何预告，暂列观察）
- reject (28): @merijncrypto（个人KOL号，只喊 $instar 与宗教/行情内容，非项目官号，无自有发行。）, @LQDmanzana（LQDM 平台代币已上线并进入 FAQ/上线后讲解阶段，属已发币项目，非极早期可参与。）, @mcquonalds（$MCQ 已在 Sentry 上线并完成空投、满100天运营，属已发币项目，不符合极早期门槛。）, @Im0x24（个人Alpha/NFT研究员号，只发第三方项目 GTD 抽奖，非项目官号。）, @RemiDaking（个人 NFT 玩家/CM 号，发日常与二级复盘，非项目官号。）, @0xKnownxd（个人内容作者/NFT交易员号，发第三方项目点评与2027清单，非项目官号。）, @Money_1Dollar（Solana 上 $1 meme 币推广号，代币已运行两年，属已上线老标的。）, @KarstenPalmer（个人AI开发者号，做字体/anti-detector工具，与加密打新无关。）, @paskywallet（已发币($Pasky)且为成熟钱包产品，非极早期打新）, @amiasmg（QED 投资人个人号，非项目官号）, @voutwallet（已上线成熟 RGB 钱包产品，非极早期）, @unseendotmoney（已上线并有交易量/代币，非极早期）, @QEDInvestors（老牌风投机构号，非打新项目）, @EaglyFi（已上线 prop firm 产品，非极早期打新）, @Bakxys（LayerZero 高管个人号，非项目官号）, @epayelysium（$EPAY 已于 12-22 迁移并在 Uniswap v4 正式开盘交易，属已发币项目，不符合极早期收录。）, @LayerZero_Labs（LayerZero Labs 公司公告号，ZRO 早已上线流通，属成熟基础设施，无早期参与机会。）, @ArtificeSystems（ART 已于 12-22 完成从 JEST 的迁移并开放交易，属已发币项目，非极早期。）, @blakecduncan（Alchemy 工程师个人账号，仅技术评论，无项目发行或参与入口。）, @LoopScale（Solana 链上信贷协议，3.6 万粉丝、产品成熟运行，属老项目非极早期。）, @HalseyHuth（PayBox/Moonpay 团队成员个人号，以行业评论为主，无项目发行或参与入口。）, @PayBox（AI Agent 钱包产品已多端上线运营，4.5 万粉丝，属成熟基础设施，非极早期。）, @kleffew94（x402 白皮书共同作者个人账号，内容为观点与评测，无项目发行信息。）, @caleb_banister（LayerZero Labs 联合创始人个人号，推文稀少且无项目预告，ZRO 已成熟上线。）, @arilitan（个人账号（前LayerZero COO），非项目官号，无任何打新或挖矿线索。）, @extendedapp（$XTEN已正式发行上线并进入回购销毁与空投签署阶段，非极早期项目。）, @Quicknode（成熟区块链节点与数据基础设施平台，非打新/早期发射类项目。）, @zellic_io（安全审计与研究服务公司，无代币发行与早期参与入口。）
- 404/失效 (1): @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3579)：ufNext=2329, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['Elysium']
