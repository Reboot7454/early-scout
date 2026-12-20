# RESULT R3268

- 时间：2026-12-21 05:29 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 79（SmartFollow 17、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 2、五核心栏 KW 0、Mentions 0 + 候选复核 44）
- GetXAPI: balance_total 123.675 -> 123.593 | spendUsdEst≈0.0770
- smartFollow: {"calls": 17, "newHits": 0, "errors": 1}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2364 -> 2414 (kept=50)
- laneReads: {"LayerZero": false, "Tape/电路": false, "GIWA": false, "DogeEVM": false, "BTC": true, "Starknet": true, "kwCore_打新": false, "kwCore_挖矿": false, "kwCore_台子/Meme": false, "kwCore_CAS20": false, "kwCore_GO盘": false, "kwCore_Elysium": false}
- keywordPromoted=12 nonNft=8 | keywordSentToDs=12 | nonKwSentToDs=10 (probed=35)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=2 | dsFallback=false
- docsSynced: true (candidates=390, bytes=2918871)

## 新收录 (2 张)

- inkintosh｜Inkintosh｜@Inkintosh｜打新｜focus:false｜links.x=https://x.com/Inkintosh｜Ink 链官方号 $IKT + Companion NFT 项目，352 粉、fwing 19，圣诞空投仍在进行，并预告 ink 数月内上线，极早期且仍可参与。
- debotscience｜Red Genesis / DeBot Science｜@debotscience｜打新｜focus:false｜links.x=https://x.com/debotscience｜Solana 去中心化机器人研究官方项目号，建号 1 天、fwing 0、有独立官网，连发 R3D Genesis 演示视频，属极早期官号预告。

## 观察 / 拒绝

- watch (0): 无
- reject (20): @BiaLos（个人 NFT 艺术家、KOL 号，仅点评 Chimera 等他人项目，不是项目官方账号。）, @CryptoClash_ink（Ink 链 NFT 卡牌对战游戏，$CLASH 与奖励已发放、赛制已上线，且官号自 09-15 停更，属已上线游戏。）, @marksoares（个人开发者、意见领袖账号，内容为 AI 开源倡议与观点，不是项目官方号或打新标的。）, @kobler_official（Bitget EU COO 个人号，内容为行业新闻转发与祝贺，非项目官方发行账号。）, @imagineagi（YC F25 的 B2B AI 内容营销 SaaS，已正式上线且非加密打新项目。）, @DamianoNotes（AI 内容创作者、KOL 个人号，推文为工具教程与引流链接，无项目发行。）, @gmi_fun（Solana 卡牌抽卡对战游戏，官号 0 条推文、仅 24 粉，既属游戏类也无任何官号预告信号。）, @SolRanch（Solana Play-to-Earn 农场游戏，$RANCH 与 Gold Pass 已上线、赛事与奖池在进行，属已上线游戏。）, @nadochain（已上线运行中的PoW链，非极早期可参与打新项目。）, @AdamWeitsman（个人号，NFT收藏与抽奖，非项目官号。）, @OxSimpleFarmer（个人号，讨论股票代币与投资观点，非极早期项目官号。）, @MrBlack4384（个人艺术家号，NFT二级市场讨论，非项目官号。）, @CminerB0x（KOL/空投猎人个人号，非项目官号。）, @369GameStudios（游戏项目且已上线并暂停，非极早期打新。）, @bull_and_bean（社区/合作公告号，无自有代币发行或mint，非极早期打新项目。）, @ccshark64（个人号，NFT闲聊与转发，非项目官号。）, @hoopaverse（个人号，NFT讨论与推广，非项目官号。）, @AcaiWars（个人艺术家号，仅转发他人free mint，非项目官号。）, @ClutchMarkets（StonkBrokers 已发 $STONKBROKER 且销毁 6 亿枚、Clock In 4.0 已上线运行，属已发币的成熟台子，非极早期仍可参与的新盘。）, @MegaPunks_BTC（2023 年比特币 Ordinals 10k 合集已上线满一年，推文仅为社区问候与像素图，无新 mint/预售预告，已非极早期。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3269)：ufNext=2414, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['Elysium']
