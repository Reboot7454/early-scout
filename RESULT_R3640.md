# RESULT R3640

- 时间：2026-12-29 02:45 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 142（SmartFollow 18、UF 批量 4 次覆盖 50 号、Must 4、ThinWatch 批量 19、六薄栏独立 KW 7、五核心栏 KW 6、Mentions 4 + 候选复核 68）
- GetXAPI: balance_total 110.997 -> 110.993 | spendUsdEst≈0.0000
- smartFollow: {"calls": 18, "newHits": 1, "errors": 0}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2262 -> 2312 (kept=50)
- laneReads: {"LayerZero": true, "Tape/电路": true, "GIWA": true, "DogeEVM": true, "BTC": true, "Starknet": true, "XLayer": true, "kwCore_打新": true, "kwCore_挖矿": true, "kwCore_台子/Meme": true, "kwCore_CAS20": true, "kwCore_GO盘": true, "kwCore_Elysium": true}
- keywordPromoted=53 nonNft=51 | keywordSentToDs=24 | nonKwSentToDs=10 (probed=42)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=10 ; flash(thinking=True) empty/unparsed (finish=length) -> fallback json_object ; deepseek-flash(thinking=False,json_object) ok n=10 ; deepseek-flash(thinking=True) ok n=4 | dsFallback=false
- docsSynced: true (candidates=441, bytes=3041125)

## 新收录 (3 张)

- nodewraiths｜Node Wraiths｜@NodeWraiths｜打新｜focus:false｜links.x=https://x.com/NodeWraiths｜极早期项目官号仅 2 条推、13 粉，1 条带图链接预告；有独立官网，定位 2,222 个 @RobinhoodCrypto 像素 Wraiths，仍可参与。
- hexkins｜Hexkins｜@hexkins｜打新｜focus:false｜links.x=https://x.com/hexkins｜官号极早期（tw=2、fwing=1），已发「coming soon to @ethereum」预告并附媒体，符合极早期官号预告收录。
- hiendexe｜Endexe｜@hiendexe｜打新｜focus:false｜links.x=https://x.com/hiendexe｜官号极早期且持续发布RGB NFT白名单开放预告，明确可参与。

## 观察 / 拒绝

- watch (4): @pawupdotsh（命中基础设施/Marketplace 规则兜底转 watch | DS原判: DogeOS 生态极早期代币发射台官号（tw=90、fol=63），测试网已开放、仍可参与，获 @DogeOS 背书。）, @crownbitnft（官号0推文，仅bio称Free Mint on Ink，无官号预告内容，暂列观察。）, @HumanBehindArt（官号0推文，仅bio与官网，无官号预告，暂列观察。）, @inkbitsv4（官号0推文，仅bio称onchain collectibles on Ink，无官号预告，暂列观察。）
- reject (27): @albusxyz（个人KOL/社区运营者，非项目官号，无自身发行或打新动作）, @jravise332（极低互动个人号，仅零散提及他人项目，无自有项目预告）, @uniqtrace（CA告警工具/基础设施，非打新标的）, @BagWorkersHQ（NFT抽奖/粉丝艺术创作者，非项目发行方）, @mimcoinbtc（已发币上线项目($MIM)，非极早期）, @Aki_DesRois（AI动漫视频创作者，非加密项目）, @ganjathang（个人号，所建@perpupfun属perp协议，非打新且非官号）, @Lotion_joe（个人交易KOL，仅评论行情与代币，无自有项目）, @Bandit_IRL（个人号，仅推广他人代币(@dphnAI)，无自有项目）, @0xLamps（个人号，讨论AI与社交话题，无打新动作）, @Oringold_（个人中文 KOL 号，只解读 CAS20 叙事，没有自身项目，也没有可参与的发行，按规则属于媒体/KOL。）, @CyreneAI（已成熟运营的项目发行/融资平台，多个项目已在其 Launch Stream 上线，不是极早期。）, @amiasmg（个人账号（QED 合伙人），不是项目官号，内容为 fintech 投资观点。）, @ethnimbus（以太坊客户端基础设施团队的官方号，属于基础设施类，不收录。）, @trapdaddyvoss（个人艺术家账号，主要在二级市场拍卖 1/1 作品，不是项目官号。）, @QEDInvestors（老牌 fintech 风投机构的官方号，不属于加密打新项目。）, @Bakxys（LayerZero Labs CBO 的个人账号，不是项目官号，且相关项目已成熟。）, @LayerZero_Labs（LayerZero 已发币上线（$ZRO）的成熟项目，不属于未开盘的极早期新收录范围。）, @blakecduncan（个人号，内容为区块链基础设施与AI工具讨论，非项目官号。）, @QuanpegArt（$QPEG已发币上线并有CA与DexScreener页面，属已上线项目。）, @LoopScale（成熟借贷协议，已上线多链产品，非极早期打新。）, @HalseyHuth（个人号，内容为AI与x402讨论，非项目官号。）, @KINKon_Ink（$KINK已发币且FCFS与公开mint阶段已结束，属已上线项目。）, @PayBox（已上线钱包/支付基础设施，非极早期打新项目，且无 mint/预售可参与信号。）, @kleffew94（个人号（x402 共同作者），非项目官方推特，不收录。）, @HODLonAnubis（已发币上线并上 CoinGecko，属已上线老 meme 项目，不再极早期。）, @AstraCoreGlobal（钱包基础设施官号，非打新项目官方，仅推广第三方 whitelist。）
- 404/失效 (2): @https, @marygooneratne
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3641)：ufNext=2312, mentionsNext=['Starknet', 'Tape/电路', 'GIWA'], mentionsNextRest=['挖矿']
