# RESULT R3766

- 时间：2026-12-31 19:31 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 142（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 18、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 108.484 -> 108.475 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2328 -> 2378 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=62 nonNft=51 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=43)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=389, bytes=2992270)

## 新收录 (4 张)

- rigtopianft｜Rigtopia｜@RigtopiaNFT｜打新｜focus:false｜links.x=https://x.com/RigtopiaNFT｜官号 12-21 自发布「The oil rush is on-chain. Are you ready? Apply here」申请开放，账号极早期（fwing=3、仅 1 推），符合极早期官号预告收录。
- bihaonft｜BI HAO 毕浩｜@Bihaonft｜打新｜focus:false｜links.x=https://x.com/Bihaonft｜官号 bio 自宣 999 枚 FREE NFT「coming soon to @OpenSea on BNB Chain」，账号极早期（fol=53、fwing=1），属官号自行预告的可参与免费 mint 项目。
- alayerfun｜aLayer｜@aLayerfun｜台子/Meme｜focus:false｜links.x=https://x.com/aLayerfun｜X Layer 上的极早期发射台/交易终端（支持自设费率、锁仓、跟单与 dev 狙击），官号 12-31 新建当日连发上线公告，属仍可参与的极早期发射台。
- inkdogesclub｜Ink Doges Club｜@inkdogesclub｜打新｜focus:false｜links.x=https://x.com/inkdogesclub｜Ink 链极早期官号，官宣 1,888 只免费 mint、WL 开放中（drop EVM），1 月 3 日 mint，仍可参与。

## 观察 / 拒绝

- watch (3): @Muppetsink（INK 链极早期项目有官网与定位，但官号 0 推文、未自行发布任何 mint/上线预告，先列观察。）, @luciaprotocol（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 项目官号处于 Pre-TGE：Season 1 空投进行中、闭测开放报名，TGE 定 2027 Q1，尚未发币，仍可参与。）, @DohmFinance（官号确认债券周已于 10/1 关闭，主网尚未上线且三个月未更新，当前无任何可参与入口，只列观察。）
- reject (27): @x098KIT（抽奖互动型个人号，无项目官网与上线/铸造预告，不属极早期项目官号。）, @0xNakel（NFT 合作经理个人号，内容为替其他项目发 GTD/抽奖，非自身项目官号。）, @cocohearts（个人研究/评论号，谈 AI 与研究观点，无项目、代币或预告。）, @MichaelSpyder_（非洲旅行博主个人号，内容为旅途见闻，与加密打新无关。）, @spark888（行情/打狗 KOL 个人号，内容为交易心得与项目点评，非新项目官号。）, @Franky7（个人交易/评论号，内容为体育、活动抽奖与 AI 手游话题，无自身项目预告。）, @PoW_Odie（先是 Kaspa/ZKas 的 PoW 个人 KOL，$ZKAS 已上线并有主网应用，非项目官号且无新发项目。）, @Treggs6（个人号（Seedplex 建设者），谈 Launch to Seed 理念与转推，非项目官号且无自营早期 mint。）, @amiasmg（QED 投资人个人号，Fintech 播客/文章内容陈旧，无加密打新事件。）, @StarknetBro（Starknet 社区 meme 图号，内容仅「Important.」配图，非项目官号、无发行。）, @leftclickbuynft（2009 年老艺术家号（leftclicklabz/clubz_fun），内容为艺术 NFT 日常，无新项目或早期 mint 预告。）, @QEDInvestors（老牌 fintech 风投机构号，只发行业报告与人物访谈，非项目方且无任何早期发行。）, @bestinslotxyz（BRC20 维护者/BISDEX 老项目，产品与代币早已上线，属成熟项目而非极早期。）, @StarkMoustache（$STACHE 已在 Starknet/Pumpfun 上线 80 多天、已发币并有 CA，属已上线 meme 而非早期发行。）, @ZKas_X（ZKas 隐私链原生币已上线并有钱包集成、SDK 与区块运行数据，属已发币上线项目，非极早期打新。）, @Bakxys（LayerZero Labs CBO 的私人账号，只转发与感想，不是项目官方推特。）, @LayerZero_Labs（LayerZero 主体公司号，仅两条关于从二级市场增持 ZRO 的公告，代币早已上线。）, @Ducatstable（Ducat 主网 12/16 已上线并有奖励代币与稳定币在运行，属已上线项目，非极早期。）, @blakecduncan（Alchemy 工程师个人技术账号，非任何项目官方推特。）, @LoopScale（Loopscale 为已上线的 Solana 借贷协议，财库级体量与常态运营公告，非极早期。）, @HalseyHuth（投资人/建设者个人账号，内容为 x402 与 AI 工具评论，非项目官号。）, @PayBox（PayBox 产品已在 iOS/Android/桌面全端上线并有 4.5 万粉，属成熟 AI 钱包基础设施，非早期打新。）, @kleffew94（个人账号，内容为 agent 界面与模型评论，非项目官方推特。）, @caleb_banister（这是 LayerZero Labs 联合创始人的个人号，仅转发和闲聊，没有任何可参与的极早期打新或发射项目。）, @arilitan（这是前 LayerZero COO 的个人号，推文极少且为生活内容，没有项目预热。）, @antseed（ANTS 已发币并进入 staking 与治理阶段（AIP-8、epoch 38），属于已上线的基础设施项目，不是极早期打新。）, @DefinitiveFi（2022 年起的老项目，Flash API 已被 OpenSea、Matcha 等接入，属于成熟基础设施，不是极早期打新。）
- 404/失效 (1): @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3767)：ufNext=2378, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['台子/Meme']
