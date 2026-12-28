# RESULT R3639

- 时间：2026-12-29 02:16 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 144（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 111.058 -> 111.042 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 2, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2212 -> 2262 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=30 nonNft=30 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=44)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=441, bytes=3041190)

## 新收录 (1 张)

- hypeid-fun｜HypeID｜@hypeID_fun｜Elysium 生态｜focus:false｜links.x=https://x.com/hypeID_fun｜官号 12-28 新建、仅 6 条原创推文，.hype 域名身份 + 一键发币已部署 Elysium，仍可注册参与，属极早期可参与项目

## 观察 / 拒绝

- watch (2): @jravise332（极早期低关注被 alpha-1 捕获，但内容琐碎、未确认是项目官号，仅提及 @inkpirates）, @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: ）
- reject (31): @euricius_（个人KOL喊单 $offrouter 等代币，非项目官号，无自建项目预告）, @lilbro（个人交易/吐槽号，内容为 memecoin 与预测市场闲聊，非官号）, @albusxyz（个人号，宣布与他人合建 Mavericks DAO，属个人社区运营者而非项目官号）, @uniqtrace（已上线的 Telegram CA 提醒/AutoBuy 工具，属基础设施，非极早期打新项目）, @BagWorkersHQ（2023 年起的 NFT 艺术家/赠品号，做 fan art 与 giveaway，非极早期打新）, @mimcoinbtc（$MIM 已发币上线的老项目，本轮只预告将在 Ink 上做内容更新）, @ganjathang（个人开发者号，自述构建 @perpupfun（Solana 永续协议），属衍生品基础设施与个人号）, @Lotion_joe（高互动个人行情/观点 KOL 号，非项目官号，无早期发行线索）, @Bandit_IRL（个人研究员号，持续喊单已发币的 $dphnAI 与某 base infer 合约，非项目官号）, @Oringold_（）, @CyreneAI（）, @HODLonAnubis（）, @ethnimbus（）, @trapdaddyvoss（）, @Gocarlinhabtc（）, @AstraCoreGlobal（）, @Anubis_Labs（）, @Rocket_Swap_（）, @aaemX1（个人/KOL 号，时间线仅 gm 与情绪化文字，无项目官号身份与任何打新或 mint 预告）, @MeteoraEco（2024 年即建立、3 万条推文的 Meteora 成熟生态号，内容为行情新闻与社区活动，非极早期）, @_itzsammy（个人号，推文全为社会/政治观点，无任何加密项目或打新预告）, @xiaozhanyangx（TapeOut 社区开发者个人号，仅在推广自己的 TapePing 客服应用，非新项目官方发行号）, @maksimmoon（个人玩家号，主推已上线的 DOGE MOON 游戏，属游戏且非极早期官号）, @pluto3003（个人 Ordinals KOL 号，为已有 BRC-20 代币 $BTTY 喊单，无新项目发行）, @CryptoLoser9（TapeOut 生态 KOL/作者个人号，讨论已上线流通代币与小说项目，非新项目官号）, @Ingalandia（Starknet 生态贡献者/解释型个人号，内容为技术科普与宏观数据，无项目发行）, @Artemis_XBT（非 unseen 官号（bio 指向 @unseendotmoney），且产品已有 $20M 交易量、非极早期新发行）, @Leandro99613768（个人社区成员号，仅1条原创推文谈自制的$DOG小游戏，无官号项目预告，非项目官方推特。）, @EMPEROR158519（个人内容创作者号，仅在TapeOut生态提创意（TapeWiki Quest/Chipet），非官方项目号且无发行预告。）, @UmbraPrivacy（已上线成熟隐私协议，36K粉、2156推文、$20M私密交易量，属老项目非极早期。）, @runeworldfun（多人在线像素RPG游戏，$RUNES已流通并有二级成交，属游戏且非极早期。）
- 404/失效 (3): @https, @vect_fun, @The
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3640)：ufNext=2262, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['打新']
