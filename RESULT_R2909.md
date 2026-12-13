# RESULT R2909

- 时间：2026-12-13 17:01 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 154（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 2、ThinWatch 批量 19、六薄栏独立 KW 6、五核心栏 KW 6、Mentions 4 + 候选复核 58）
- GetXAPI: balance_total 36.798 -> 36.633 | spendUsdEst≈0.1520
- smartFollow: {"calls": 18, "newHits": 0, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 3116 -> 49 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=76 nonNft=66 | keywordSentToDs=19 | nonKwSentToDs=10 (probed=64)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; flash(thinking=True) err (The read operation timed out) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=9 | dsFallback=false
- docsSynced: true (candidates=408, bytes=2914732)

## 新收录 (3 张)

- lumeotechnology｜Lumeo｜@lumeotechnology｜打新｜focus:false｜links.x=https://x.com/lumeotechnology｜极早期官号（tw=79、fwing=13）持续发布品牌视觉工具预告视频，已发CA且仍可参与，符合极早期官号预告收录。
- fulvioapezzi｜STOODERS｜@fulvioapezzi｜打新｜focus:false｜links.x=https://x.com/fulvioapezzi｜官号持续发布 STOODERS NFT 预告视频与图片（tw=4808），明确「getting closer/soon to be unleashed」，属极早期 NFT 项目预热。
- idlexnetwork｜Idlex｜@idlexnetwork｜挖矿｜focus:false｜links.x=https://x.com/idlexnetwork｜极早期 GPU 供给网络官号（tw=261、fwing=28），已发CA并持续更新产品进展，仍可参与。

## 观察 / 拒绝

- watch (0): 无
- reject (26): @JetJadeja（创始人的个人号在推广 tiny.xyz 交易所的 beta 版，属于个人号加已上线交易平台，并非打新发行，因此不收。）, @HoodRichies（这是 NFT 抽奖和行情转推的 KOL 账号，并非项目官方账号，而且只转推他人售罄的消息。）, @TelcoinTAO（Telcoin 协会的运营实体，属于成熟老项目，只有年末会议和文章，没有打新环节。）, @odetteonchain（0DTE 期权产品已经在 Base 上线并开展周赛，没有新的发行或铸造，因此不属于打新。）, @sadbryce（Turnkey 联合创始人的个人号，讨论安全与 PQC，属于基础设施及个人账号，不收。）, @swunicorn（个人号，在做 Creatorgen AI 产品，并分享生活与活动，不是项目官方打新账号。）, @tj_littlejohn（个人号，主要是产品和闲聊，tapkit 只是 iPhone agent 工具，没有打新内容。）, @ryanli（SurfAI 和 Logits 联创的个人号，分享 AI 研究合作，属于个人与基础设施，不收。）, @shan3v（个人开发者号，发布 Rust 模拟器和 AI agent 玩具，没有项目发行，不收。）, @LordWarship（个人 KOL 号，发布行情梗和品牌估价小工具，没有官方项目发行，不收。）, @longbowlend（Robinhood Chain 借贷协议已上线运行，非极早期打新，且无官号预告。）, @BitMask_App（RGB 钱包老项目，GOAT mint 已结束，非极早期。）, @crypto_ninjas（新闻资讯媒体号，非项目官号，不收录。）, @RGB_Bitcoin（RGB 协议官方信息号，基础设施非打新项目。）, @0xHedgehood（已上线产品（iOS testflight、covered call），非极早期打新。）, @newonpolsia（平台用户公告聚合号，非项目官号，无打新标的。）, @perps（Solana 永续合约资讯/榜单号，非极早期打新项目。）, @rooqtrade（已发币 $ROOQ 并上线测试网交易，非极早期。）, @flarememecoins（Flare meme 币数据核查媒体号，非项目官号。）, @BlowFlyHQ（NFT 项目已发币/发行，GRUBZ 合作开放，非极早期打新。）, @AbsurdbunnyABSB（官号内容为新闻搬运+软文推广已发币项目 DBTC，非极早期可参与打新，属已上线老项目推广。）, @Payward（Kraken 母公司大型金融集团官号，非极早期打新项目。）, @pantheonvaults（已上线运营的代币化创作者指数金库，非极早期可参与打新。）, @qivaliseu（欧洲银行联盟支持的欧元稳定币，属合规稳定币发行，非打新项目。）, @Anchorage（大型加密托管银行官号，非极早期打新项目。）, @RWA_xyz（RWA 数据仪表盘媒体/数据平台，非极早期打新项目。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R2910)：ufNext=49, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['打新']
