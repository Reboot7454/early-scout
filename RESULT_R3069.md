# RESULT R3069

- 时间：2026-12-17 01:59 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 151（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 60）
- GetXAPI: balance_total 147.239 -> 147.067 | spendUsdEst≈0.1490
- smartFollow: {"calls": 18, "newHits": 2, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1765 -> 1815 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=48 nonNft=42 | keywordSentToDs=20 | nonKwSentToDs=10 (probed=60)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) err (The read operation timed out) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 | dsFallback=false
- docsSynced: true (candidates=412, bytes=2879746)

## 新收录 (1 张)

- litepad｜lite｜@litepad_｜台子/Meme｜focus:false｜links.x=https://x.com/litepad_｜极早期发射台官号，官网litepad.fun，已上线launch功能并持续推送更新，仍可参与。

## 观察 / 拒绝

- watch (2): @MRMARKETETH（项目官方号极早期且有独立域名与$MRMKT定位，但0条推文、无预售/mint确认，简介暗示代币或已可买，先观察核实参与方式。）, @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: DogeOS上极早期可编程发射台，官号仅6条推文，官网pawup.dog，社区已开放，仍可参与。）
- reject (27): @mnt_rushmore（高中生个人号，分享青少年创业/黑客松，非加密项目官方推特。）, @kelsey_pedersen（OpenAI Codex 员工个人号，日常/职场推文，非加密项目官方号。）, @swissjack888（匿名个人 Degen 号，20 条全为转推无原创，无项目主体与官方预告。）, @KambingBasih（个人/机器人号展示 Meteora DLMM 做 LP 收益，非项目官方，无打新/发射信息。）, @ric0seq（Point Nine 风投个人号，谈机器人/投资观点，非项目官方推特。）, @mecalor0x（NFT/打新 KOL 个人号，内容为点评他人项目 mint，非项目官方推特。）, @lukeigel（个人号推广其 AI 产品 Kino，非加密打新项目官方账号。）, @mak1111222（个人号做私钥马赛克悬赏社会实验，非项目官方号，非打新发射。）, @DanAkarca（AI 芯片公司 Callosum 创始人个人号，介绍 Arbor 产品，非加密打新项目。）, @perptools（已上线运营的perp DEX，非极早期，且为DEXTools官方产品。）, @SpiderPool_com（老牌矿池，2014年创建，已运营多年，非极早期。）, @Cuverseofficial（比特币矿机托管服务商，属基础设施/挖矿服务，非打新项目。）, @crypto_ninjas（新闻媒体/KOL号，纯新闻解读，非项目官号。）, @OctoPeepsNFTs（老NFT项目，2022年创建，已运营多年，非极早期。）, @RugBusterAI（Solana rug检测工具，属基础设施/工具，非打新项目。）, @repponet（已发币上线运营的AI评估基础设施，非极早期。）, @f2pool（老牌矿池，2018年创建，已运营多年，非极早期。）, @jackrockz77（个人CM/KOL号，非项目官号，且内容为他人项目推广与社区合作。）, @Norafinancexyz（BRL稳定币已上线Solana/Ethereum/Base/Polygon，属已发币上线项目。）, @hades_privacy（已发币（有CA）且产品已上线，属已上线老项目，非极早期。）, @Satflow（Ordinals交易市场已上线运营多年，属老项目。）, @itsovercall（已发币$OVER且产品已上线运营，属已上线项目。）, @xmaquina（RCM协议已上线且为代币化投资平台，属已上线项目/基础设施。）, @triton_one（Solana RPC/验证者基础设施服务商，属基础设施，非打新项目。）, @tydrohq（借贷市场已上线且规模达$1B，属已上线老项目。）, @Re7Labs（DeFi金库/风险管理服务商，属基础设施且已上线运营。）, @forevermoney_ai（Bittensor TAO桥接/RWA平台已上线运营，属已上线项目。）
- 404/失效 (1): @GIWA_by_
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3070)：ufNext=1815, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['打新']
