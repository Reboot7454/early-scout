# RESULT R3070

- 时间：2026-12-17 02:25 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 155（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 147.043 -> 146.873 | spendUsdEst≈0.1530
- smartFollow: {"calls": 18, "newHits": 3, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1815 -> 1865 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=66 nonNft=58 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=60)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=412, bytes=2879942)

## 新收录 (0 张)

- 无新增收录

## 观察 / 拒绝

- watch (1): @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 极早期DogeOS发射台官号，官网/社区已开放，仍处测试网可参与阶段）
- reject (33): @ElevenCreative（ElevenLabs 官方创意产品账号（配音、音效、MCP），是成熟公司产品宣传号，非任何代币/资产极早期首发，也无 mint/预售。）, @swissjack888（个人 KOL 号（bio「Getting rugged since 2001」），本轮时间线全为转推、无自有项目官宣，不满足「项目自己的官方推特」。）, @KambingBasih（个人 LP 收益日志号（Meteora DLMM 晒 +$8/+$16/+$25 收益），非项目官号、无发行或开盘动作。）, @mecalor0x（土耳其语 NFT 收藏/打新 KOL 个人号，内容是点评 civvies、halfface 等他人项目，属第三方提及方而非项目官号。）, @lukeigel（Kino（trykino）创始人个人开发者号，内容是 AI 模型/音乐代码实验，无任何代币发行入口。）, @mak1111222（个人号做「马赛克私钥 1 BNB 悬赏」社会实验，并夹杂被盗维权，不是项目官方推特、无可参与的发行。）, @DanAkarca（CallosumAI 联合创始人个人号发布 AI 算力层「Arbor」品牌公告，属 AI 基础设施，无任何链上发行或 mint 入口。）, @julian_arcium（Arcium 联创个人号，本轮 20 条全为转推、无任何原创官宣，且 Arcium 为已运行项目，非极早期。）, @thehollywood_1（影视/情感话题搬运号，发短剧视频与情感提问，无任何项目、代币或数字资产发行。）, @fair_vc（Fair 基金号且 bio 已挂代币合约（0x7D92…CB07），属已发币项目，按规则不予收录（还有 Dune 数据/研报内容）。）, @perptools（已上线成熟永续DEX，非极早期项目，无打新参与窗口）, @SpiderPool_com（2014年成立的成熟矿池，已公告美股合并交易，非极早期项目）, @crypto_ninjas（加密新闻研究媒体号，非项目官号，无打新或发射行为）, @OctoPeepsNFTs（2022年成立的老NFT项目，新合集预计2027年，非极早期且无具体mint）, @repponet（已发币并上线AI评估产品，有持续回购销毁，非极早期）, @LayerZero_Labs（LayerZero Labs官方公司号，成熟项目，仅发布ZRO增持公告）, @caleb_banister（LayerZero联合创始人个人号，非项目官号，无打新信息）, @arilitan（前LayerZero COO个人号，非项目官号，无打新或发射信息）, @amiasmg（QED Investors合伙人个人号，非项目官号，无打新信息）, @QEDInvestors（老牌 fintech 风投机构，非极早期打新项目，且与 LayerZero 无实质关联。）, @Bakxys（LayerZero Labs CBO 个人号，非项目官号，也无新 mint 或早期参与机会。）, @blakecduncan（个人技术号，聚焦 Alchemy/以太坊基础设施，非极早期打新项目。）, @LoopScale（已上线的订单簿借贷协议，非极早期新项目，也无新 mint/预售。）, @HalseyHuth（个人身份为主，聚焦 Moonpay/Paybox 与生态推荐，非新项目官号。）, @PayBox（AI Agent 钱包/卡片产品已上线多端，属成熟基础工具，非极早期打新。）, @omniriskio（加密风险情报分析产品，属基础设施/数据服务，无早期发行或参与机会。）, @Norafinancexyz（巴西雷亚尔稳定币生态已上线多链并发币，非极早期可参与项目。）, @f2pool（2013 年起运营的老牌比特币矿池，属成熟挖矿基础设施，非打新。）, @hades_privacy（已有 BNB 链 CA 且产品已上线，属已发币项目；Elysium 仅“coming soon”无具体部署细节。）, @jackrockz77（个人 CM 账号，非项目官号；相关 WL/免费 mint 多为转述与拉群，不符合新收录只认项目官号。）, @Satflow（已上线多年的 Bitcoin Ordinals 交易/借贷平台，非极早期打新，官号无新 mint/预售。）, @itsovercall（已发币 $OVER 且产品/落地页已上线，属已上线平台，非极早期可参与打新。）, @xmaquina（RCM Protocol 已 live 且项目成熟，属已上线基础设施/资产平台，非极早期打新。）
- 404/失效 (1): @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3071)：ufNext=1865, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['挖矿']
