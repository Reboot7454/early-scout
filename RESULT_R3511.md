# RESULT R3511

- 时间：2026-12-26 10:16 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 130（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 52）
- GetXAPI: balance_total 114.172 -> 114.171 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2046 -> 2096 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=25 nonNft=24 | keywordSentToDs=16 | nonKwSentToDs=10 (probed=38)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=6 | dsFallback=false
- docsSynced: true (candidates=419, bytes=2996344)

## 新收录 (1 张)

- qrena-fun｜qrena.fun｜@qrena_fun｜台子/Meme｜focus:false｜links.x=https://x.com/qrena_fun｜官号刚创建、推特仅13条，自述Epoch 1已上线、六AI agent用真钱在Aster交易且签名抗量子，极早期仍可参与。

## 观察 / 拒绝

- watch (1): @QuantumArena_（产品与CA已上线（agents fully live、DEX已付），近期仅有产品更新，无新mint或打新节点，先列观察。）
- reject (24): @yugenioo（个人视角的 NFT 数据观察与行情评论账号，不是项目官方账号，也没有可参与的 mint 或预售。）, @Mahoragapolymat（个人号，以转推为主；自我定位为 vibecoding 和 Agentic Engineer，没有官方项目或打新预告。）, @wslhca（NFT 收藏者个人号，在刷 BlockBond、ink20、Genera 的邀请链接，不是项目官方账号，也不是首发方。）, @astra_hood（Robinhood Chain 动漫 PFP 官号，但 mint 已在 7-8 月完成，属于已上线项目，不符合极早期打新要求。）, @Twoinklock（$TWO 代币已发币上线并有合约地址，产品为金库工具，属于已上线基础设施，不是极早期可参与的打新。）, @0xAvii1（个人号，仅为 SeizeCTRL、OvOS、idiotsbtc 的社区管理员，没有自有项目或官方预告。）, @dilgsy（BAYC、Chimpers 藏家个人号，只发收藏与买卖闲聊，不是任何项目官方账号。）, @kerlve（web3 内容创作者、@0xMiden 贡献者的个人号；itia genesis 是转述的第三方 mint 信息，不是官号确认，因此不建卡。）, @skizdidlyidler（个人号，内容为时政吐槽与日常；12-23 的「Coming soon」没有可核对的官方项目，也没有参与者入口。）, @bercankilic（Micro-AGI 创始人的个人号，发布 AI 数据采集与行业评论，不是项目官方账号，也不属于打新品类。）, @TheCryptoPills（Micha Klein 的Crypto Pills老NFT系列（2021起持续二级销售），非极早期新项目。）, @Rafacampos271（$DOG社区粉丝个人号，仅发布自制小游戏预告，目标$DOG已上线老项目。）, @MichaKlein1（艺术家个人号，内容为旧Crypto Pills作品与音乐视频转发，非项目官号新发射。）, @Jova_Beta（$DOG社区KOL号，内容为已上线$DOG的圣诞祝福与音乐视频推广，非新项目。）, @ThaCryptoSaiyan（加密说唱歌手个人号，为$DOG纪录片/音乐视频做宣传，非新项目官号。）, @J72MeDia（足球集锦剪辑号，与加密无关。）, @Avimanyutwt（个人号，bio仅称stealth mode创业，推文为Devin免费额度和游戏吐槽，无项目名/合约/发射预告。）, @3d_punk（成熟NFT艺术家个人号，近期为行情复读，10月旧白名单帖非当前极早期项目。）, @xing8047（这是自称「B神信徒」的 TapeOut 个人号，内容多为短链和游戏充值拉人，不是项目官方号。）, @Jiajia_OKX（这是 OKX 官方社区大使、品牌经理的个人号，内容为直播抽奖和抗量子签名科普，不是早期项目。）, @EMPEROR158519（这是个人分析师号，多为 TapeOut 生态转发、反馈和红包互动，不是项目官方号。）, @dogdatabtc（这是 Bitcoin 上 $DOG 生态的配套数据终端、DOG CITY 产品；$DOG 代币早已上线，没有新打新机会。）, @0xhamoon（这是个人 KOL，用「sharing alpha」喊单多个 memecoin（$aeon/$TIBBIR 等），不是项目官方号。）, @PledgyLive（$Pledgy 代币已在 Pumpfun 上线流通，属于已发币项目；虽然产品和招募大使计划将上线，但已没有新的打新机会。）
- 404/失效 (1): @qaidotfun
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3512)：ufNext=2096, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['台子/Meme']
