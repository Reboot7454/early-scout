# RESULT R2977

- 时间：2026-12-15 03:32 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 130（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 5、Mentions 3 + 候选复核 28）
- GetXAPI: balance_total 24.038 -> 23.869 | spendUsdEst≈0.1280
- smartFollow: {"calls": 18, "newHits": 9, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 282 -> 332 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": false, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=73 nonNft=68 | keywordSentToDs=9 | nonKwSentToDs=5 (probed=66)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=stop) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=4 | dsFallback=false
- docsSynced: true (candidates=382, bytes=2839232)

## 新收录 (2 张)

- sealmind-tech｜SealMind｜@sealmind_tech｜台子/Meme｜focus:false｜links.x=https://x.com/sealmind_tech｜项目官方号，账号仅建 3 天、fwing 5，连续发视频预告 SEAL 持有者新功能（AI Council、Agent Market、Seal Vault），极早期仍可参与。
- exominevip｜Exomine｜@exominevip｜挖矿｜focus:false｜links.x=https://x.com/exominevip｜项目官方号，公布 $CLM 在 Base 上公平发射（无极早期投资/无预售、95% 挖矿产出）并称后续批次将至，仍可参与；虽无具体钟点仍应收录。

## 观察 / 拒绝

- watch (0): 无
- reject (12): @adamamcbride（个人 KOL/评论号（EmblemVault CSO），推文为观点闲聊，无自身新项目预告。）, @kokos_p0v（个人生活号，TikTok 链接，推文为日常闲聊，与加密项目无关。）, @WCMC_Podcast（播客/媒体号，访谈算力金融话题，无自身代币或早期参与机会。）, @skysupersonic（个人 Ordinals/Runes 观点号，2018 年老号，无自身新项目或可参与档期。）, @bitflow（Stacks 上已上线的成熟 DEX（36k 粉），推文为限价单功能与活动，属老项目。）, @crypto_ninjas（加密新闻媒体号，内容为 CAS20、量子安全等资讯解读，非项目方。）, @GraniteBTC（已上线的比特币借贷协议（app 已运行、积分计划在推），属成熟老项目。）, @VelarBTC（已上线 Bitcoin DeFi/PerpDEX 老项目，近期为漏洞与流动性事故公告。）, @one_bns（BNS 已是 Stacks 上运行多年的成熟身份协议，非极早期新项目。）, @ArkadikoFinance（Arkadiko 为 Stacks 上老牌稳定币协议，已上线多年，非极早期。）, @CelestiaOrg（账号已迁移至 @Celestia，无原创推文，非项目官号。）, @KaspaCurrency（非官方账号，自称无关联评论号，0 推文，非项目官号。）
- 404/失效 (1): @cronos_chain
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R2978)：ufNext=332, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['GO盘']
