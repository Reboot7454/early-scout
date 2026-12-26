# RESULT R3551

- 时间：2026-12-27 06:16 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 115（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 44）
- GetXAPI: balance_total 113.296 -> 113.288 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 929 -> 979 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=15 nonNft=15 | keywordSentToDs=12 | nonKwSentToDs=10 (probed=27)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=2 | dsFallback=false
- docsSynced: true (candidates=408, bytes=2987606)

## 新收录 (2 张)

- phasmdotfun｜Phasm｜@phasmdotfun｜打新｜focus:false｜links.x=https://x.com/phasmdotfun｜项目官方号，账号极新、仅1条推文，公开发布Phasm早期定位并明确从Solana起步，符合极早期官号收录条件。
- wickperps｜WICK｜@wickperps_｜打新｜focus:false｜links.x=https://x.com/wickperps_｜官号极新（4推、2粉）已发「Launching shortly」预告并公布 $WICK CA 开盘，X Layer 上 qorbit 发射的一键 perps，仍可参与，按极早期官号预告收录。

## 观察 / 拒绝

- watch (2): @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: DogeOS 上模块化发币基础设施，官号宣布 testnet 全面开放、可用 $DOGE 建币并交易，尚未发币的极早期项目，收录。）, @SultanCriollo（个人号，仅分享他人项目 DAEMONS（@charvelario）候补链接称 minting opens soon，非该项目官号，按第三方提及列 watch 不建卡。）
- reject (18): @DipaWeb3（个人KOL/CM账号，内容以抽奖和转发为主，不是项目官方推特。）, @SkeleBuddies（2023年已上线NFT项目，当前为节日抽奖和防骗公告，非极早期新项目。）, @FrizCollects（个人创始人账号，关联SkeleBuddies等成熟NFT项目，非新项目官方号。）, @Hey_Nahid_（内容创作者/KOL账号，推文以科普、互动和接单推广为主，不是项目官方推特。）, @celar_cc（项目已公开亮相，定位为后量子AI资本市场的机密计算基础设施，属基础设施且非打新发售。）, @salekper（创始人个人账号，近期无原创推文，且关联Sterling Labs非新打新项目。）, @mas_0xx（个人社区成员/KOL账号，内容为交易感想和meme，不是项目官方推特。）, @gloamlabs（隐私基础设施公司官方号，发布Pleat区块链研究预览和Raspel语言，规则明确基础设施不收。）, @0xLurpis（个人研究者/KOL账号，内容为行业评论和AI话题，不是项目官方推特。）, @CrawlScan_（代币扫描工具已运营数月（40万+次扫描、持币分级订阅已上线），属基础设施且有既有代币，无新打新窗口，不收。）, @Avimanyutwt（个人号，自述 stealth 创始人但内容为 Devin 优惠、AI 工具与随想，无项目官号预告，不收。）, @EMPEROR158519（个人号，多为转推并分享 TapeOut 生态项目（如 Chipet）介绍，非项目官号、无打新窗口，不收。）, @Checker1crypto（抗量子赛道研究/KOL 号，输出榜单与科普线程，仅项目大使身份，非项目官号，不收。）, @JITUI_Bnb（BNB 链交易员/KOL 个人号，讨论抗量子签名与 meme 币，非项目官号，不收。）, @UltraHardMoney（比特币与货币经济学科普媒体号，2022 年起长期运营，无新项目或打新窗口，不收。）, @xing8047（个人号，仅 1 条原创且为纯链接，其余全为转推，无项目官号预告，不收。）, @guduchaobi1015（个人中文交易员KOL，只发行情吐槽与人生感悟，非项目官号，无任何 mint/预售/上线预告。）, @Deestar（个人KOL（对接到的关键词是XLayer），只发空投、行情与巨鲸八卦，非项目官方推特，无自建盘口或参与入口。）
- 404/失效 (1): @https
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3552)：ufNext=979, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['台子/Meme']
