# RESULT R3071

- 时间：2026-12-17 02:59 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 154（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 58）
- GetXAPI: balance_total 146.853 -> 146.685 | spendUsdEst≈0.1520
- smartFollow: {"calls": 18, "newHits": 2, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1865 -> 1915 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=47 nonNft=41 | keywordSentToDs=19 | nonKwSentToDs=10 (probed=64)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=9 | dsFallback=false
- docsSynced: true (candidates=412, bytes=2880158)

## 新收录 (0 张)

- 无新增收录

## 观察 / 拒绝

- watch (2): @MRMARKETETH（账号创建仅1天、2条推，但 $MRMKT 已上线 Ethereum 并公布 CA，属已发币非极早期未开盘，列观察。）, @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: DogeOS生态极早期发射台，官号预告ready/社区开放，仍可参与）
- reject (27): @mynameislunaar（个人摄影/创意号，内容为婚礼与拍摄照片，无任何加密项目、代币或预告。）, @swissjack888（个人交易/KOL 号，时间线 20 条全为转推，无自有项目、官网或打新预告。）, @KambingBasih（个人 Meteora DLMM 流动性晒单号，非项目官号，无代币或开盘计划。）, @DanAkarca（AI 芯片/算力公司 Callosum 联创个人号，发布 Arbor 异构算力产品，非链上打新项目。）, @julian_arcium（Arcium 联创个人号，时间线 20 条全为转推，无自有打新或开盘信息。）, @thehollywood_1（影视/情感段子搬运号，粉丝4092但关注仅10，内容与加密打新无关。）, @fair_vc（多智能体基金 Fair 已发币并在运营（bio 已挂 CA），属已上线项目而非极早期打新。）, @AgentRack_work（Robinhood Chain 上的 GPU 算力市场，属基础设施且已发 CA、产品已上线，不符合极早期打新门槛。）, @mnt_rushmore（高中生个人号，内容为 Founders School 与青少年黑客松，无加密项目。）, @perptools（已上线运行的perp DEX，非极早期，且为成熟产品）, @SpiderPool_com（老牌矿池，2014年成立，已宣布SPAC上市，非极早期）, @crypto_ninjas（新闻资讯媒体号，非项目官号）, @repponet（已发币上线并有收入与回购，属成熟项目非极早期）, @CronosNetwork（老牌公链官方号，2020年成立，非极早期）, @f2pool（老牌矿池，2013年运营至今，非极早期）, @jared（个人生活号，非项目官号）, @hades_privacy（已发币上线并有CA，属已上线项目非极早期）, @spongemochi（TapeOut生态个人开发者号，非项目官号）, @xiaozhanyangx（个人开发者/KOL 号，推广自建 TapeOut 导航与小工具，非项目官号也未发起打新，老号（2014）已长期活跃。）, @jackrockz77（个人 CM/合作中介号，代他人项目（Noodle_Fi、FeedTheFireRH）发 WL 份额，非项目官号。）, @Satflow（2023 年成立的比特币 Ordinals 交易/借贷市场，产品已上线多月，属老项目而非极早期。）, @itsovercall（$OVER 已发币并上线预测市场产品，有真实用户与首单赔付机制，属已发行上线项目。）, @xmaquina（57k 粉丝的机器人 RWA 项目，RCM Protocol 已在 Base 上线并开放登记，非极早期。）, @triton_one（Solana RPC/验证者基础设施服务商，2021 年至今成熟运营，属基础设施老项目。）, @tydrohq（Tydro 为 Ink 上 Aave 借贷市场，规模已达 10 亿美元并接入 Kraken Pro，属已上线成熟 DeFi。）, @Re7Labs（2021 年成立的 DeFi 金库策展与风控机构，托管多链已上线金库，非极早期项目。）, @forevermoney_ai（已上线的 TAO/子网代币跨链桥与 RWA 平台，有奖励面板与真实池子，非极早期。）
- 404/失效 (1): @GIWA_by_
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3072)：ufNext=1915, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['台子/Meme']
