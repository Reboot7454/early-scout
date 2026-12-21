# RESULT R3319

- 时间：2026-12-22 07:01 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 56（SmartFollow 17、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 0、五核心栏 KW 1、Mentions 0 + 候选复核 30）
- GetXAPI: balance_total 119.983 -> 119.924 | spendUsdEst≈0.0540
- smartFollow: {"calls": 17, "newHits": 0, "errors": 1}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1797 -> 1847 (kept=50)
- laneReads: {"LayerZero": false, "Tape/电路": false, "GIWA": false, "DogeEVM": false, "BTC": false, "Starknet": false, "kwCore_打新": true, "kwCore_挖矿": false, "kwCore_台子/Meme": false, "kwCore_CAS20": false, "kwCore_GO盘": false, "kwCore_Elysium": false}
- keywordPromoted=6 nonNft=2 | keywordSentToDs=5 | nonKwSentToDs=10 (probed=16)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=5 | dsFallback=false
- docsSynced: true (candidates=355, bytes=2878240)

## 新收录 (3 张)

- 0x-vikato｜Vikato (VIKATO NFT)｜@0x_Vikato｜打新｜focus:false｜links.x=https://x.com/0x_Vikato｜项目官号，12-20 宣布 VIKATO WL 已开放、1,111 枚 $1 mint 且官网可参与，属极早期仍可参与，无需具体钟点。
- harajukupopnft｜Harajuku Pop｜@HarajukuPopNFT｜打新｜focus:false｜links.x=https://x.com/HarajukuPopNFT｜项目官号，Pixels 团队新系列，仍在预热（艺术大赛、1/1 预览、#wenhpop），极早期且可通过 Discord 参与。
- openlatent｜LATΞNT (OpenLatent)｜@openlatent｜打新｜focus:false｜links.x=https://x.com/openlatent｜项目官号，12-22 宣布 Season 00 开放并放出 waitlist（即将上 Robinhood 生态），极早期且仍可加入。

## 观察 / 拒绝

- watch (1): @milo_labs（仅 26 粉、0 推文、官网存在且被 smart-accounts 追踪，但官号从未发布任何 mint/预售/参与公告，无法确认可参与，列观察不建卡）
- reject (11): @Gathi32（NFT 收藏者个人号，内容是晒藏品与收藏观点，无任何自己的项目或 mint 预告）, @girlnamednisa（个人生活号，推文为演出/蹦迪日常，与加密项目或 mint 无关）, @CaptainChiotte（0 条官号原创、仅转推的 degen 个人号，无自营项目或预告）, @r_a_b_z（个人像素/AI 艺术家号，Pixelateids 及 agentnfts 属已上线成熟项目，不是极早期打新）, @LevelsCommunity（交易喊单 Discord 社群号，0 推文、无代币发行或 mint 预告，属付费交易群而非打新项目）, @eliasmufa（Collide Capital 投资人个人号，推文为 AI 行业观点与招聘信息，无项目发行或 mint 预告）, @Vechki（Web3/AI 内容 KOL 个人号，推文为科普、涨粉互动与工具分享，无自营项目或 mint 预告）, @BlackRockBase_（冒用 BlackRock 名义的 Base 链代币喊单号，已将合约放出并公开叫卖，属已上线代币且冒充品牌风险极高）, @orbie_robot（开源家用机器人硬件项目，链上部分仅为 peaq 环境感知数据网络的设想，无代币发行或 mint，按基础设施不收）, @firstholder_eth（这是用捐赠 gas 代持免费 NFT 的长期运行账户，不发行自身新项目、非极早期，不能作为打新入口。）, @xlayer（0 推文、0 粉丝、空 bio，疑为老牌公链/基础设施号，无任何极早期打新预告。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3320)：ufNext=1847, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['打新']
