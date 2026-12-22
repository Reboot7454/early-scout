# RESULT R3323

- 时间：2026-12-22 09:01 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 67（SmartFollow 17、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 1、五核心栏 KW 2、Mentions 0 + 候选复核 32）
- GetXAPI: balance_total 119.674 -> 119.604 | spendUsdEst≈0.0650
- smartFollow: {"calls": 17, "newHits": 0, "errors": 1}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1997 -> 2047 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": false, "GIWA": false, "DogeEVM": false, "BTC": false, "Starknet": false, "kwCore_打新": false, "kwCore_挖矿": true, "kwCore_台子/Meme": false, "kwCore_CAS20": false, "kwCore_GO盘": false, "kwCore_Elysium": true}
- keywordPromoted=10 nonNft=10 | keywordSentToDs=6 | nonKwSentToDs=10 (probed=27)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=6 | dsFallback=false
- docsSynced: true (candidates=355, bytes=2879200)

## 新收录 (0 张)

- 无新增收录

## 观察 / 拒绝

- watch (3): @LitecoinVM（Litecoin生态zkVM，测试网已运行一年多、5万关注，偏基础设施，无mint或预售入口，暂列watch。）, @Greywick_hq（极早期Canton资产发行商（277粉、新号），官号已发listing与储备页coming soon预告，但暂无mint或公开参与入口，列watch并持续跟踪。）, @xlayer（0条推文、无简介、58粉，仅被@TapeLaunch第三方watch关联，官号自身无任何发言或预告，列watch不建卡。）
- reject (13): @girlnamednisa（个人生活号，推文是演唱会闲聊，无项目官方信息与任何打新预告。）, @CaptainChiotte（个人Degen号且全部为转推，无官号原创预告，无项目主体。）, @r_a_b_z（艺术家个人号，42件1/1作品已在二级市场流通，属于已上线老NFT，不是新发售。）, @BlackRockBase_（已公布合约地址并在推广交易，属已发币上线代币，且为蹭品牌项目，不符合新收录。）, @orbie_robot（开源家用机器人硬件项目，无代币发行/mint计划，非加密打新。）, @poweruserlg（个人AI安全/模型观察账号，无项目主体、无代币或mint预告。）, @hyperagentapp（AI初创公司产品已上线，已有大量客户案例与视频，非极早期，也不涉及代币发售。）, @solac3（个人号，只是join他人AI infra项目orbio，不是项目官方号，也无mint/代币预告。）, @donovanchoy（分析型个人号，内容是行业评论与观点，无任何项目mint或预售。）, @hesxbett（在线博彩网站推广号，用注册码送免费旋转，属博彩GO盘而非加密打新。）, @CanaryFunds（老牌ETF发行商，SOLC、HBR、INJC等多只ETF已上市运营，不是极早期打新标的。）, @perptools（DEXTools官方永续DEX，产品与Season 2积分已运营，并已发$TOOLS，非极早期打新。）, @XMAQUINA（RCM Series 01已开售，属美英等受限辖区的证券票据发行，非加密打新且非极早期。）
- 404/失效 (1): @sparkdotfi
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3324)：ufNext=2047, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['Elysium']
