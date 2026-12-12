# RESULT R2863

- 时间：2026-12-12 18:01 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 153（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 2、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 66）
- GetXAPI: balance_total 44.169 -> 44.007 | spendUsdEst≈0.1510
- smartFollow: {"calls": 18, "newHits": 1, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 816 -> 866 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=36 nonNft=30 | keywordSentToDs=23 | nonKwSentToDs=10 (probed=59)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=3 | dsFallback=false
- docsSynced: true (candidates=431, bytes=3013191)

## 新收录 (0 张)

- 无新增收录

## 观察 / 拒绝

- watch (1): @STARKPerps（12-12 才在 STARKPad 发射代币并已上 DEX，属已发币上线，暂列观察。）
- reject (32): @Hector001X（个人NFT爱好者号，只晒自己申请他人白名单，无自有项目官号预告）, @morenatiyahh（拉各斯模特/创意人个人生活号，与加密项目无关）, @yaowenjiaozi_（KOL/社区CM个人号，内容为游戏体验与二级市场晒收益，无自有项目预告）, @galenlowkey（个人号发perps观点长文，无官号铸造/上线预告与可参与入口）, @CalypsoMeme（Solana meme 已 pump.fun 发币上线并有CA与DEXScreener行情，属已上线不收录）, @IMDK312（交易KOL晒单号，只喊他人代币涨幅，无自有项目官号预告）, @ittaia（密码学研究者个人号，发布科普博客，非项目发行方）, @Graham_008（个人号讨论AI agent与$PAYAI，无自有项目官号预告）, @Mcatxmr（$MCAT 已在 Stonkfun 发币上线，并有DEX行情，属已上线项目）, @Qepe_OnSol（量子Pepe meme已公布唯一CA并在Solana上线，属已发币项目）, @BreathOfEstova（已公测上线的 Monad 链游，游戏类别明确排除）, @crypto_ninjas（加密新闻研究媒体号，非项目官方，不收）, @playcambria（$RSGP 已发币上线的链游，非极早期）, @Dogepay_DRC20（已发行 Doge DRC-20 代币及市场，非极早期）, @lakzonevn（第三方每日 Mint 日历聚合号，非项目官方）, @NoosProtocol（已发币并运营的 AI Agent 结算层，非极早期）, @rwaperp（已上线运营的 RWA 永续平台，非极早期）, @flarememecoins（Flare meme 币数据核查工具号，非打新项目）, @ZeroKnownHQ（Robinhood 链代币安全基础设施工具，按基础设施排除）, @MaHaDi71Dm（个人 KOL 免费铸造/GTA6 内容号，非项目官方）, @OndoPerps（Ondo 旗下股票/商品永续合约已在 app 上线可交易，属已上线成熟产品，非极早期打新。）, @James_Gets_It（Legion 团队成员个人号，内容是代发 Republic 抽签任务，非项目方官号首发。）, @Firelightfi（Firelight 保险层已在多链运行，TVL 与 APR 数据齐全，属已上线成熟 DeFi 项目。）, @FlareDevHub（Flare 官方开发者基础设施账号，发布升级与提案说明，属基础设施不收。）, @ConnorSullie（Firelight CSO 个人号，发布团队观点与招聘信息，个人号不收。）, @AmbagaKassogue（Kaspa 爱好者个人号，转推为主，仅评论链上转账，无项目预告。）, @xing8047（TapeOut 生态个人 KOL，内容为带返佣链接的拉新与充值招募，个人号不收。）, @FindleysFinance（美股基本面分析个人号，内容为 META/COST 等个股观点，非加密打新。）, @FortySaidIt（以 Rainbet 博彩推广和猎奇视频为主的 KOL 号，属 GO 盘推广，不收。）, @DX_VAI_（自述为KOL和商务合作的个人号，仅转发推广TapeOut/$BEM内容，非项目官方号。）, @ChipWorksRWA（Base上RWA平台，$CHIPS已发币上线并有DEX行情，属已上线项目，非极早期。）, @EMPEROR158519（自述Crypto Analysts的分析师个人号，推广TapeOut生态，无自有可参与项目。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R2864)：ufNext=866, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['Elysium']
