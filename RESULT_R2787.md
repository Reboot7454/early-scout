# RESULT R2787

- 时间：2026-12-11 03:37 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 137（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 5、Mentions 4 + 候选复核 60）
- GetXAPI: balance_total 17.024 -> 16.889 | spendUsdEst≈0.1350
- smartFollow: {"calls": 18, "newHits": 6, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 133 -> 183 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=31 nonNft=27 | keywordSentToDs=21 | nonKwSentToDs=9 (probed=46)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: flash(thinking=True) empty/unparsed (finish=stop) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 | dsFallback=false
- docsSynced: true (candidates=439, bytes=3462076)

## 新收录 (0 张)

- 无新增收录

## 观察 / 拒绝

- watch (0): 无
- reject (30): @coingecko_api（CoinGecko 官方 API 账号，属基础设施/数据服务，非打新项目）, @hapecorp（零推文、无任何官号预告或项目信息，无法确认打新动作）, @studwud（个人号，宣传自研链游 The Crypt，属游戏非打新）, @Tomooze_（个人号，全为转推无原创预告，无打新信息）, @longwoodlabs（老牌 GameFi 工作室，全为转推，已发币上线项目）, @YabThem（个人 KOL 号，内容为生活/推广，非项目官号）, @ryanyoon_eth（个人分析师号，内容为 RWA/行情研究，非项目官号）, @MattyIceCO（个人号，讨论做市商/代币经济，非项目官号）, @ryanbozarth（Dakota CEO 个人号，稳定币基础设施，非打新）, @wearejpegfrens（已上线 NFT 合集，进行二级拍卖，非极早期打新）, @generalmatter（美国铀浓缩工业公司，非加密项目，无代币/铸造可参与。）, @longbowlend（Robinhood Chain借贷协议已上线运行，属基础设施已发币上线类。）, @HollowedNFT（2,222枚NFT已mint售罄并转Opensea二级，无法参与首铸。）, @PathRobotics（工业焊接机器人公司，非加密项目，无代币/铸造。）, @GldstnOnChain（Goldstein指数基金已在Robinhood Chain运行、$GLDSTN已质押发币，非早期。）, @Quotrons404（ERC-404系列NFT已在Opensea大量成交、活动运行中，非早期可参与。）, @choplogsapp（Chop已发$CHOP代币、chNVDA等产品上线，非早期项目。）, @ixsfinance（2021年老项目，$IXS已在Robinhood Chain运行，属老项目上线类。）, @UpochTech（面向AI代理的检查点基础设施，已发CA并在主网上线，属基础设施类。）, @HeyResearch（安全研究/情报实验室，已发CA，属基础设施服务类非打新。）, @CieloFinance（交易终端已上线运营、官号在推具体交易功能，属成熟产品非极早期打新）, @stabledash（媒体访谈节目账号，只做创始人访谈直播，非可参与项目）, @DX_VAI_（个人 KOL 号，内容为 TapeOut 等项目的推广转发，非项目官号）, @perptools（已上线的永续 DEX 产品，属成熟协议非极早期打新）, @James_Gets_It（个人策展号，替他人项目发 allowlist/抽奖信息，非项目官号）, @EMPEROR158519（个人加密分析号，内容为 TapeOut/BEM 推广文案，非项目官号）, @Underworld_NFTs（2019 年起的老 Cosmos NFT 生态，已发币并有质押/拍卖，非极早期）, @fair_vc（多智能体基金工具，已公布代币合约、网站即将上线，属已发币工具非打新）, @blmario669（个人中文加密评论号，无项目方身份与打新点）, @cryptolution101（个人分析师/YouTuber 号，内容为 Ordinals/Runes 评论，非项目官号）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R2788)：ufNext=183, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['GO盘']
