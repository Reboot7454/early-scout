# RESULT R3806

- 时间：2027-01-01 15:31 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 139（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 107.342 -> 107.317 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 1, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1211 -> 1261 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=36 nonNft=31 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=39)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=388, bytes=2997856)

## 新收录 (2 张)

- hoodchimps88｜Hood Chimps｜@HoodChimps88｜打新｜focus:false｜links.x=https://x.com/HoodChimps88｜项目官号官宣 Robinhood Chain 上 1,111 只像素猴免费 mint（0 ETH、仅 gas、2/钱包），GTD→FCFS→公售分阶段且现处公售持续期，仍可参与。
- duygusaltk｜PATINA (Duygu)｜@duygusaltk｜打新｜focus:false｜links.x=https://x.com/duygusaltk｜艺术家本人官号官宣 PATINA 于 2027-01-07 在 OpenSea 发售，400 件全链上 1/1，GTD 0.012/FCFS 0.015 ETH，尚未开盘仍可参与。

## 观察 / 拒绝

- watch (4): @conesdotfun（零推文、无官网无定位，仅Discord alpha-1捕获，信息不足无法判断。）, @luciaprotocol（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 项目官号宣布 AI agent 营销协议闭测开放、Pre-TGE 空投 Season 1 进行至 1 月中、TGE 计划 2027 Q1，仍属极早期且可参与。）, @InkBoundsNft（项目官号 2026-12-29 新建、零推文零互动，无官网也无任何 mint/白名单入口，无法参与，列入观察待官号发声后重判。）, @TheAntAcademy（老牌 NFT 教育/研究号（2022 年创建、14.5 万推），本轮仅称 School of NFTs 藏品“被领走”，未给出 mint 时间、价格或参与入口，先观察。）
- reject (28): @Badiaserra（个人号，内容为招聘与行业评论，无项目打新预告。）, @Digtownxyz（浏览器挖矿游戏，已发币上线并重发代币，属游戏类且非极早期。）, @CryptoProwess（个人收藏者/评论号，讨论CC0与铭文观点，无项目打新预告。）, @CryptoRunnersGG（浏览器像素RPG游戏，官号明确No game token，属游戏类排除。）, @drylinemix（个人艺术家号，内容为作品分享与@bitrotz品牌宣传，非项目官号。）, @WildLands__（浏览器MMO游戏，官号称Soon for the token但属游戏类，按规则游戏不收。）, @dougen_btc（Ordinals收藏者个人号，内容为收藏与推荐，无项目打新预告。）, @nft_brewer（个人交易者号，讨论他人项目与行情观点，非项目官号。）, @liangsays（媒体MTS联合创始人个人号，内容为节目与AI评论，非项目打新。）, @leftclickbuynft（2009 年创建的老牌艺术家/成熟厂牌（leftclicklabz、clubz_fun）个人化官号，推文为 GM 与作品日常，非极早期新项目，本轮也无新开盘或参与入口。）, @Treggs6（个人 KOL/从业者账号，推文为观点与对 Launch to Seed 项目的评论，无自有项目官宣或可参与的预售/mint 入口。）, @sonsofsatoshi0（Sons of Satoshi Ordinals 项目，最新官号原创停在 2026-06，已上线售卖、属老项目且半年无新预告。）, @amiasmg（QED Investors 投资人个人号，推文为播客与 fintech 观点分享，非项目官号、无任何打新动作。）, @QEDInvestors（全球 fintech 风险投资机构官号，内容为行业报告与监管解读，非打新标的。）, @Bakxys（LayerZero CBO 个人号，仅评论与已上线 ATLAS 宣传，无任何可参与的早期发行。）, @LayerZero_Labs（LayerZero 官方号，ZRO 早已发币，仅财库增持公告，老项目无早期机会。）, @blakecduncan（Alchemy 工程师个人号，讨论 AI 智能账户与以太坊升级，无项目发行。）, @LoopScale（Solana 借贷协议老项目，产品与金库已上线，仅收益与风控公告。）, @HalseyHuth（PayBox 成员个人号，内容为 AI agent 支付观点，无可参与发行。）, @PayBox（已上线成熟产品（iOS/Android/Web），4.5 万粉丝，无任何早期发行预告。）, @kleffew94（x402 合著者个人号，仅 AI agent 界面观点，无项目发行或参与入口。）, @caleb_banister（LayerZero 联创个人号，长期不活跃且无任何新项目/发行预告。）, @arilitan（LayerZero 前 COO 个人号，仅转推与旧文，无项目发行预告。）, @omniriskio（AI 风险情报内容号，连续发观点帖，无 mint/预售/白名单或参与入口。）, @EudemoniaCC（OKX Web3 Growth 负责人个人KOL号，非项目自己官号，无任何新项目打新线索）, @Astraluna66（占卜师+加密内容创作者个人号，无项目官方属性，无任何 mint/预售线索）, @liuxiaolin（仅 2 粉丝、1 条推文“working”，无官网、无项目定位、无预告，无法确认为项目官号）, @mboilyETH（艺术家个人号（非项目官号），DMT-CENT 已拍卖上线，非极早期且已无可参与窗口）
- 404/失效 (2): @https, @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3807)：ufNext=1261, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['台子/Meme']
