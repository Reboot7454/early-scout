# RESULT R3771

- 时间：2026-12-31 22:02 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 155（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 108.423 -> 108.413 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 1, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2578 -> 2628 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=38 nonNft=31 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=55)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=402, bytes=3009066)

## 新收录 (7 张)

- iv-itia｜ITIA (I Think Its Art)｜@Iv_ITIA｜打新｜focus:false｜links.x=https://x.com/Iv_ITIA｜ITIA Genesis 官号已确认 12-29 上线并开放申请，极早期艺术项目
- pe-itia｜ITIA (I Think Its Art)｜@Pe_ITIA｜打新｜focus:false｜links.x=https://x.com/Pe_ITIA｜ITIA 联合创始人官号，确认 Genesis 日期 12-29，极早期项目
- newborn2027｜NEWBORN｜@newborn2027｜台子/Meme｜focus:false｜links.x=https://x.com/newborn2027｜官号极早期(tw=2)已发 $NEWBORN 在 Mosh 上线，仍可参与
- seacitizens404｜Sea Citizens on Ink｜@SeaCitizens404｜打新｜focus:false｜links.x=https://x.com/SeaCitizens404｜官号极早期(fwing=5)预告 1,500 NFT 明日上线 Manta 交易所，免费 mint 可参与
- inkvoidnfts｜INKVOID｜@InkvoidNFTs｜打新｜focus:false｜links.x=https://x.com/InkvoidNFTs｜官号确认 INKVOID mint 明日上线，1,800 NFT，白名单开放
- alan-oneth｜ALAN｜@alan_onETH｜打新｜focus:false｜links.x=https://x.com/alan_onETH｜官号极早期(tw=14)预告 ALAN 白名单领取即将关闭，Ink 链 NFT 项目
- justpuddinx｜Pudding Finance｜@justpuddinx｜台子/Meme｜focus:false｜links.x=https://x.com/justpuddinx｜极早期小号（fwing=2）新推出 Pudding Launchpad，官号亲自宣布、仍可参与建币，符合早期发射台收录条件。

## 观察 / 拒绝

- watch (3): @luciaprotocol（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 官方号仍处 Pre-TGE：$LCI 空投 Season 1 进行中、closed beta 开放，TGE 定 2027 Q1，极早期且仍可参与。）, @DohmFinance（Alkanes Bitcoin L1 储备协议，Bonding 已于 10/1 关闭、主网未上线，当前无明确可参与入口，列观察待主网公告。）, @Fcfsproject（Robinhood Chain 发射台及 $FCFS 代币均已上线运营，非新 mint，观察后续是否有新发射活动。）
- reject (24): @chaddu（高尔夫球场实体项目，非加密打新，无代币或mint）, @zerotorich（KOL 抽奖号，非项目官号，仅转发他人 mint 信息）, @aymandefi（KOL 营销号/播客主持，非项目官号）, @sr_faucet（Solana meme 币已上线且粉丝增长中，非极早期可参与）, @leftclickbuynft（成熟艺术家个人号（知名藏品 2 万+推文、2009 年建号），内容为日常/名言分享，无新项目发行或参与窗口。）, @Treggs6（Seedplex 从业者个人号，仅发表代币设计与行业观点，官号未发出任何 mint/预售或参与入口。）, @swarmiumio（Elysium 链上 AI agent 基础设施（console/SDK/命令行），无代币、无 mint 或打新计划，属基础设施不收。）, @93bitmap（中文 KOL/媒体个人号，以解读他人项目（Dogfers 等）为主，自研 TapeSmart 硬件仍在选型代工阶段，无官号发行。）, @StarknetBro（Starknet meme/兄弟会社区号，推文仅为图片配短句，无项目、无 mint、无参与入口。）, @bestinslotxyz（BRC20/BRC2.0 头部维护方与 BISDEX 已上线多时的老项目，非极早期。）, @StarkMoustache（$STACHE 已在 Pumpfun 上线约 82 天并流通交易，属已发币项目，非极早期。）, @Ducatstable（Ducat 主网已于 12/16 上线、UNIT 借贷金库已运行，非极早期发行。）, @noir_wallet（隐私钱包已上线运营（v2.3.2 更新、可安装），属成熟产品，非极早期打新或可参与 mint。）, @StarknetDegenz（$DEGENZ 为已有社区 meme 币的「复活」喊单，非早期新发或可参与开盘。）, @mfanyu17（个人 KOL 行情/交易心得号，非项目官方推特，不收。）, @Emmy42750（个人生活向账号（宗教、足球、心愿清单），与加密打新无关。）, @RGBAssociation（RGB 协议协会机构号，发公告/漏洞赏金/座谈，属基础设施组织，无 mint 或早期参与机会。）, @Fantoumi（成熟 Doge 艺术家个人号（tw 6 万+），非极早期打新项目，无 mint/预售机会。）, @bluuhourz（个人追星/生活向账号（K-pop、49ers），与加密打新无关。）, @EMPEROR158519（TapeOut 生态建设者个人号，宣传已上线产品（TapeTape、Fusebox），非极早期可参与 mint 的新项目。）, @Chinedux8ia（这是尼日利亚个人生活、财富话题账号，没有任何加密项目首发或可参与动作，属于个人号，不收录。）, @xing8047（这是个人 KOL 和社区成员号，个人观点表达较多，在为 TapeOut/BEM 社区做推广和抽奖；它不是项目方官号，也没有新发行。）, @0x_in4nn（这是个人内容或影视作品号，在宣传已上线的 $BEM 与 TapeOut 影片，只有 3 条原创推文；它不是项目官号，也没有可参与的新首发。）, @OhadBarta（这是 StarkWare 员工的个人技术号，讲 Starknet L1 预测试网的安全设计；它不属于可参与的打新或发射项目，也是基础设施类账号。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3772)：ufNext=2628, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['台子/Meme']
