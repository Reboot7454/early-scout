# RESULT R3502

- 时间：2026-12-26 05:45 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 139（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 114.251 -> 114.246 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 5, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 1596 -> 1646 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=60 nonNft=57 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=39)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=415, bytes=2989067)

## 新收录 (3 张)

- ioksapp｜ioks｜@ioksapp｜台子/Meme｜focus:false｜links.x=https://x.com/ioksapp｜2026-12-26 新建极早期官号（15 粉、Discord #alpha-1 捕获），定位 Ink 链「反实验」，按极早期官号预告收录。
- solportalwallet｜SolPortal Wallet / Solomon NFT Tiers｜@SolPortalWallet｜打新｜focus:false｜links.x=https://x.com/SolPortalWallet｜Solana 钱包官号刚宣布 Solomon NFT 分级即将开放（0.25 SOL 起），仍可参与，属官方预告的早期打新。
- pawnchevm｜pawnch｜@pawnchevm｜台子/Meme｜focus:false｜links.x=https://x.com/pawnchevm｜极早期发射工作室官号（12-24 新建、tw25），11 条 EVM 链一键发币，产品尚可试跑参与，按发射台收录。

## 观察 / 拒绝

- watch (1): @kerlve（非项目官号，内容创作者转述 itia genesis 12/29 13:00 UTC 公开铸造信息，按第三方线索列观察。）
- reject (30): @dilgsy（个人 NFT 收藏号，讨论 Chimpers/Moonbirds/Azuki 等二级收藏买入，无自有项目或打新预告。）, @Mengmengeth（中文交易 KOL/带单引流号，发交易鸡汤、交易所引流与推广短链，非项目官号。）, @skizdidlyidler（个人创始人号，内容为政治吐槽与日常，"Coming soon" 无项目细节，非早期新项目。）, @bercankilic（micro-agi 创始人在招募自我中心视频数据采集，属公司采购/个人号，非代币发行或打新。）, @banger_city567（NFT 猎手个人挑战号（每天买 1 个 NFT 并记录），属个人自媒内容，非项目官号。）, @mykofly416（个人收藏号，内容为 JPEG Frens 持仓与抽奖转发，非项目官号。）, @MichMast（个人 NFT 收藏家号，讨论 Normies/JPEG Frens/Freedz 持仓与赠品，无自有项目预告。）, @Gathi32（个人 NFT 收藏号（Normies maxi），内容为持仓陈列与赠品转发，非项目官号。）, @amiasmg（QED 合伙人的个人号，只有金融科技/风投评论，非项目官号也无任何打新窗口。）, @TheCryptoPills（Micha Klein 的老牌 NFT 合集，推文只是卖画和旧系列推广，无新开盘可参与。）, @deadpouule（创始人个人号，Hookit 发射台已上线运行并已有代币交易，无新开盘或参与窗口。）, @DiscoveryAlert（ASX 矿业股资讯订阅产品的预告，属股票/行情类非加密打新。）, @QEDInvestors（老牌风投机构官号，仅发行业报告与组合公司宣传，无任何打新或 mint 项目。）, @Zibitechfun（Solana 后量子安全基础设施且已公布代币 mint 并上线，属基础设施+已发币。）, @OmegaVault_（Robinhood Chain 隐私/安全层基础设施，$OMEGA 地址已在简介挂出属已发币上线，不收。）, @Bakxys（LayerZero Labs CBO 个人号，Labs 已成熟且内容为 ATLAS/合作宣传，非早期打新。）, @Rafacampos271（$DOG 社区粉丝号，非项目官号，无新发射或可参与打新）, @LitmusScan（Robinhood Chain 代币安全扫描工具，$LITMUS 已发币上线，属基础设施非打新）, @LayerZero_Labs（LayerZero Labs 官方机构号，非极早期打新项目）, @EverworldPQ（Robinhood Chain 隐私混币/永续工具，已上线运行，属基础设施非打新）, @whispayxyz（后量子隐私支付层，产品已上线开发中，属基础设施非打新）, @blakecduncan（Alchemy 个人开发者账号，非项目官号）, @clanker_world（Clanker 发射台已成熟运营，非极早期项目）, @veilmere（Robinhood Chain 隐私工具，$MERE 已发币上线，属基础设施非打新）, @stubreadcloud（Robinhood Chain 代币权限读取工具，$STUB 已发币上线，属基础设施）, @Neodank_xyz（自托管钱包与跨链兑换应用，$WANK 已发币，非极早期打新）, @LoopScale（成熟 DeFi 借贷协议，非极早期且非打新项目，不收录。）, @prismprotocolhq（已主网上线并发币 $PRISM，属基础设施，非早期可参与，不收录。）, @HalseyHuth（个人开发者账号，非项目官方推特，不收录。）, @Vestflowapp（$VEST 已于 Robinhood Chain 上线，非极早期可参与，不收录。）
- 404/失效 (2): @Kizui_fun, @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3503)：ufNext=1646, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['GO盘']
