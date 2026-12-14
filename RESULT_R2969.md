# RESULT R2969

- 时间：2026-12-14 23:32 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 134（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 3、Mentions 3 + 候选复核 42）
- GetXAPI: balance_total 25.696 -> 25.54 | spendUsdEst≈0.1320
- smartFollow: {"calls": 18, "newHits": 3, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2999 -> 3049 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": false, "kwCore_台子/Meme": true, "kwCore_CAS20": false, "kwCore_GO盘": false, "kwCore_Elysium": true}
- keywordPromoted=70 nonNft=67 | keywordSentToDs=11 | nonKwSentToDs=10 (probed=63)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=1 | dsFallback=false
- docsSynced: true (candidates=382, bytes=2841326)

## 新收录 (1 张)

- allwitai｜Allwit｜@allwitai｜打新｜focus:false｜links.x=https://x.com/allwitai｜官号明确 $ALL 公平发射公开拍卖 12-15 开启，极早期仍可参与

## 观察 / 拒绝

- watch (2): @icnumbrs（极早期链上项目 ChatEVM Glyphs（Robinhood Chain 免费 10k 字模 NFT），但官号自述已 minted out，参与窗口已关，本轮只列观察。）, @QwaddlePad（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 官号明确 Genesis 免费 mint 12-18 13:00 UTC，WL 已开放，极早期可参与）
- reject (18): @samanfarid（机器人公司 Formic 创始人个人号，内容为工业机器人与政策评论，与加密打新无关。）, @computabeast（个人量子/密码学研究与科普号，weakcrypto.com 属安全扫描基础设施，非打新项目。）, @adamjlemmon（Proof 合作负责人的个人号，转发点评 agentic/身份话题，无新项目或铸造预告。）, @0xave（Frachtis VC 创始人的投资机构个人号，内容为投资与活动，非可参与打新项目。）, @crypto1000x17（0 条原创、全部转推，粉丝 55，无任何项目信息或官号信号。）, @chubbicorn206（Meme 持有人个人号（$CETS/Chubbicorns），最新原创停留在 9 月，无新项目或铸造预告。）, @midcurver（散户个人号，只聊 $purr、dmt 与邀请码，无新项目官号信号。）, @trueteller88（中文 meme 行情科普/评论媒体号，纯资讯解读，按规则不收。）, @memobinali（0 条原创、11160 条全为转推，无项目信息，判定为无效号。）, @Spawn（游戏平台产品号，非打新/发射台，且已成熟运营）, @samiul730920（个人号，仅转发 TapeOut 相关视频，非项目官号）, @orca_build（AI 编程工具产品号，非加密打新项目）, @TheNFTColl（NFT 合作/alpha 聚合媒体号，非项目官号）, @perptools（已上线成熟 perp DEX，非极早期项目）, @nftcirclexx（NFT 合作/alpha 聚合媒体号，非项目官号）, @NoosProtocol（已发币上线并持续运营的 AI Agent 生态，非极早期）, @CelestiaOrg（账号已迁移至 @Celestia，无内容）, @KaspaCurrency（账号自称是「无关联的 Kaspa 评论号」（commentary），并非项目官方推特，且 0 条推文、0 关注者，也不是极早期可参与项目，因此符合排除条件（个人/评论号、老项目已上线）。）
- 404/失效 (2): @nap, @cronos_chain
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R2970)：ufNext=3049, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['打新']
