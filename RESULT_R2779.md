# RESULT R2779

- 时间：2026-12-10 23:37 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 120（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 5、Mentions 4 + 候选复核 48）
- GetXAPI: balance_total 18.088 -> 17.97 | spendUsdEst≈0.1180
- smartFollow: {"calls": 18, "newHits": 4, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2850 -> 2900 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=22 nonNft=17 | keywordSentToDs=14 | nonKwSentToDs=10 (probed=35)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=453, bytes=3517127)

## 新收录 (5 张)

- scifico｜Science Fiction｜@scifico｜打新｜focus:false｜links.x=https://x.com/scifico｜官号仅3推、极低关注，发布预告视频，符合极早期官号预告收录
- olive｜Olive｜@olive｜打新｜focus:false｜links.x=https://x.com/olive｜官号宣布waitlist首批开放、private beta，属可参与的早期项目
- alienatedrh｜Alienated｜@AlienatedRH｜打新｜focus:false｜links.x=https://x.com/AlienatedRH｜官号仅2推、极低关注，Discord alpha-1捕获，发布预告图片
- eyescappy｜EyescCappy｜@EyesCappy｜打新｜focus:false｜links.x=https://x.com/EyesCappy｜官号确认Mint Dec 11 21:30 UTC，Robinhood链NFT，仍可参与GTD
- boons4ever｜Baby Boons (B4E)｜@Boons4ever｜打新｜focus:false｜links.x=https://x.com/Boons4ever｜官号确认 12-14 05:44 GMT（CST 12-15 01:44）mint，WL 与免费 mint 开放，仍可参与，属极早期打新。

## 观察 / 拒绝

- watch (0): 无
- reject (19): @terminum_labs（0推文无任何官号预告，属基础设施产品，非打新）, @dark_dot_bio（基因组隐私硬件项目，已成熟运营，非打新）, @TollyLabs（已发币$TOLLY并运营交易终端，非极早期打新）, @geeduppppp（个人KOL号，非项目官号，无明确打新预告）, @trade_nyx（已发币$NYX并上线交易，非极早期打新）, @RootwalletHQ（钱包已12月1日上线，非极早期打新）, @instinct_xyz（已上线 perps 交易产品、无新代币或 mint 预告，非极早期打新。）, @wearejpegfrens（OS 上已上线交易的成熟 NFT 合集，二手市场与 burn 拍卖，非极早期。）, @HollowedNFT（2,222 供应已 SOLD OUT，二级市场地板价交易，非极早期未 mint。）, @Quotrons404（ERC-404 合集已 mint 并在 OpenSea 多笔成交，成熟项目。）, @Nodemonkes（2023 年首个 Ordinals 10k 老项目，已成熟运营。）, @kinetiq_xyz（Elysium 基础设施方且已上线运营，非极早期新 mint，属基础设施。）, @RwandaMinesB（卢旺达政府矿业监管机构，非加密项目。）, @UraniumEnergy（NYSE 上市铀矿公司，股票类撞名挖矿，非加密项目。）, @perptools（DEXTools 旗下已上线 perp DEX，成熟产品，无新代币/mint 预告。）, @KushKongJr（个人 KOL 日常号（@JNova_21 小号），只替他人社区做小游戏，不是项目官号，也没有自己发行的项目。）, @DX_VAI_（个人 KOL 或代言号，密集转发 TapeOut（$BEM）宣传内容，官号是 @TapeOutWorld，其本身无发行。）, @EMPEROR158519（自称 Crypto Analysts（加密分析师）的个人号，只发 TapeOut 社区喊单图，不是项目官方账号。）, @JunFengHuang5（中文个人号（自称 web3 韭菜），只发 Ordinals 老项目（NodeMonkes、BitcoinFrogs 等）晒图，属二级市场闲聊。）
- 404/失效 (1): @custom
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R2780)：ufNext=2900, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['打新']
