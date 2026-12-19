# RESULT R3184

- 时间：2026-12-19 11:34 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 82（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 1、五核心栏 KW 2、Mentions 0 + 候选复核 42）
- GetXAPI: balance_total 130.258 -> 130.169 | spendUsdEst≈0.0800
- smartFollow: {"calls": 18, "newHits": 2, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1281 -> 1331 (kept=50)
- laneReads: {"LayerZero": false, "Tape/电路": true, "GIWA": false, "DogeEVM": false, "BTC": false, "Starknet": false, "kwCore_打新": false, "kwCore_挖矿": false, "kwCore_台子/Meme": true, "kwCore_CAS20": false, "kwCore_GO盘": true, "kwCore_Elysium": false}
- keywordPromoted=10 nonNft=8 | keywordSentToDs=11 | nonKwSentToDs=10 (probed=31)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=1 | dsFallback=false
- docsSynced: true (candidates=426, bytes=2947225)

## 新收录 (2 张)

- openweightsnet｜OWN (Open Weights Network)｜@OpenWeightsNet｜打新｜focus:false｜links.x=https://x.com/OpenWeightsNet｜极早期官号（25-12-17建号，fwing 30）已上线以太坊开放指纹注册表并在公开训练 OWN-0.1，仍可参与贡献，属可参与早期项目。
- eraworlds｜Era｜@eraworlds｜打新｜focus:false｜links.x=https://x.com/eraworlds｜极早期官号（fwing 5、tw 65）有独立官网 era.world 与预告视频，明确 waitlist 开放且产品 2027 年初发布，属官号自发预告且仍可参与。

## 观察 / 拒绝

- watch (0): 无
- reject (19): @just_zazi（个人号，原创极少（4条）且以音乐链接、转推和他人白名单为主，非项目方官号。）, @MisterMilard（个人 NFT 玩家号（eth maximalist/based），无项目官网与官号预告。）, @KurtG（个人号（@inkonchain 成员/ex-pro），非独立项目官号。）, @nft_mint_speed（第三方 NFT mint 数据播报机器人，非项目方官号，不满足只收项目自身官号的要求。）, @kus_inaa（个人 NFT 收藏者/Space 主持，内容多为他人白名单与打卡，非项目官号。）, @cruelhandeth（个人账号（inkfnd 团队成员），虽发 Kraken Launch/@ins 生态信息，但不是项目官号且为二级转述。）, @blitzkrieg1999（个人收藏号，原创极少且均为他人白名单/空投任务，非项目官号。）, @georgie_healy（个人播客主持号（In The Blink of AI），内容为访谈与个人动态，非项目官号。）, @DragonXchain（2022年老项目，$DRGX已上线并运行PoW挖矿，非极早期打新窗口，无新mint/预售可参与。）, @ohalo（农业生物科技公司（杏仁/草莓育种），与加密打新无关，账号也不在极早期。）, @nairaprop（尼日利亚CFD自营交易prop firm，非加密打新项目，无链上资产首发。）, @SoftSyncAI（AI CRM SaaS产品（Product Hunt上线），非加密/链上项目，无打新或代币。）, @Icp_chinese（TapeOut生态社区/推广KOL号，仅转发拉DEX TG群，非项目官号新发射。）, @tapexo_app（已上线运营的X抽奖工具产品，属TapeOut生态工具，非打新/新发射。）, @speeddialtv（科技新闻周播播客（YouTube/Spotify），属媒体号，非加密打新。）, @Kevin_ZX0（TapeOut社区成员个人号，做粉丝艺术与机器人，非项目官号新发射。）, @sciencedegens（中文KOL/行情科普与接工具推广的个人号，非项目官号，非打新发射。）, @celinehaverstad（SoftSyncAI联合创始人个人号，推广AI CRM SaaS，非加密打新。）, @0xstormx（个人 KOL/Mod 号，仅做 TapeOut/$BEM 内容解说与 TapeBank PRO 推广，非项目官号且 TapeOut 为已上线老项目，无新打新机会。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3185)：ufNext=1331, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['打新']
