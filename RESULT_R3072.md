# RESULT R3072

- 时间：2026-12-17 03:29 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 152（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 146.66 -> 146.494 | spendUsdEst≈0.1500
- smartFollow: {"calls": 18, "newHits": 4, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1915 -> 1965 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=70 nonNft=63 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=57)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=414, bytes=2883175)

## 新收录 (4 张)

- brokeapenft｜BrokeApe NFT｜@BrokeApeNFT｜打新｜focus:false｜links.x=https://x.com/BrokeApeNFT｜官方 NFT 账号仍在 WL 分发与 meme 预热阶段，尚未开 mint，仍可参与。
- bruhersnft｜Bruh'ers｜@Bruhersnft｜打新｜focus:false｜links.x=https://x.com/Bruhersnft｜极早期官方 NFT 号（7 推/79 粉/5 关注），有独立项目定位并发动画预热，按极早期预热必收规则收录。
- firetokengames｜FIRETOKEN｜@FireTokenGames｜打新｜focus:false｜links.x=https://x.com/FireTokenGames｜官号明确公布 $FIRE 在 PinkSale 的预售时间与轮次，Round1 已开且 10 天窗口仍可参与，属极早期代币首发
- hades-privacy｜Hades｜@hades_privacy｜Elysium 生态｜focus:false｜links.x=https://x.com/hades_privacy｜官号12-16称 soon 上线 @Enter_Elysium，属 Elysium 生态 announced 具体部署，且官网/测试/社区可参与，按 Elysium 规则收录。

## 观察 / 拒绝

- watch (1): @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: DogeOS 生态极早期发射台官号（tw=26/fwing=15），已发多条预告视频、官网上线、社区开放可参与）
- reject (29): @LubaYudasina（播客/访谈媒体个人号，无任何项目或代币打新预告。）, @ConceptHQ（AI 创业公司官号，已 out of stealth 完成融资，非加密打新。）, @PThorpe92（个人开发者账号（Postgres/PlanetScale），无项目发售预告。）, @EspressioAI（AI 营销代理机构号，仅发 webinar/营销内容，非打新项目。）, @swissjack888（官号 0 条原创、纯转推，无项目定位与预告，属个人号。）, @KambingBasih（个人 Meteora DLMM 流动性做市盈亏分享号，非项目官号。）, @MRMARKETETH（$MRMKT 已发币上线（Ethereum，有 CA），按规则已上线项目不收。）, @julian_arcium（Arcium 联合创始人个人号，0 条原创纯转推，无新发射预告。）, @perptools（DEXTools 官方永续 DEX 已上线运营、Season2 积分进行中，属已上线成熟产品而非极早期打新）, @SpiderPool_com（2014 年起运营的成熟 BTC 矿池，非极早期项目，也无打新/预售参与入口）, @crypto_ninjas（加密新闻媒体/研究频道，只做行情与政策解读，非项目官号也无发射事件）, @repponet（已有 $REPPO 代币与真实营收（$381K ARR）、持续做回购销毁，属已发币上线项目，非极早期）, @LayerZero_Labs（LayerZero 官方机构号，$ZRO 早已上线流通，本轮只是披露用 1000 万美元从公开市场增持）, @caleb_banister（LayerZero 联合创始人个人号，日常闲聊推文，非项目官号也无任何新发行）, @arilitan（前 LayerZero COO 个人号，仅转发与生活推文，非项目官号、无新发行）, @amiasmg（QED 投资合伙人个人号，只谈 fintech/VC，与任何代币发行无关）, @QEDInvestors（老牌 fintech 风投机构，推文仅为行业评论、直播与报告，无任何代币发行或打新预告。）, @Bakxys（LayerZero Labs CBO 个人号，内容为公司动态，属个人号且 ATLAS 已上线，非极早期新项目。）, @blakecduncan（Alchemy 工程师个人号，讨论 Glamsterdam 分叉与后量子签名，属个人号不收。）, @LoopScale（Solana 订单簿借贷协议，已上线并有代币，近期仅安全事件与金库公告，非极早期。）, @HalseyHuth（个人号，内容为人才推荐、投资与 MoonPay/PayBox 工作感言，属个人号不收。）, @PayBox（AI Agent 钱包/卡产品，已多端上线且官号原创极少，非极早期打新项目。）, @omniriskio（AI 加密风险情报号，推文为行情叙事文案，无产品上线预告与任何参与入口。）, @f2pool（老牌比特币矿池，推文为难度/关机价数据与合并挖矿公告，属基础设施不收。）, @jared（个人生活号，内容为红酒、旅行与心情语录，与加密打新完全无关。）, @CronosNetwork（Cronos 官方链号，内容为 CRO 销毁提案与新浏览器，老项目基础设施不收。）, @jackrockz77（社区 CM 个人号，内容为替他人 NFT/免费 mint 做 collab 宣传，非项目官号，按个人号规则不收。）, @Satflow（2023 年建立的比特币 Ordinals 交易/借贷平台，已产品上线并发行 $QBT，属老项目已上线，非极早期打新。）, @spongemochi（TapeOut 生态个人开发者号，内容为开源 SDK 与 AI 话题，非项目官号且无打新行为，按个人号规则不收。）
- 404/失效 (1): @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3073)：ufNext=1965, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['GO盘']
