# RESULT R3337

- 时间：2026-12-22 16:02 CST
- 模式：改进版单入口确定性扫盘 (`scripts/run_improved_round.py`)
- provider: getxapi（批量 `from:` OR + 降噪 `-is:retweet` 关键词 + 强制 `promote_keyword_candidates` + BSC 链上交叉线索）
- xReads: 62（SmartFollow 17、UF 批量 4 次覆盖 50 号、Must 3、ThinWatch 批量 19、六薄栏独立 KW 3、五核心栏 KW 1、Mentions 1 + 候选复核 24）
- GetXAPI: balance_total 118.489 -> 118.424 | spendUsdEst≈0.0600
- smartFollow: {"calls": 17, "newHits": 2, "errors": 1}
- onchainAndLe2h: {"checked": 21, "openedOnchain": [], "le2hHits": []}
- ufCursor: 2697 -> 2747 (kept=50)
- laneReads: {"LayerZero": false, "Tape/电路": true, "GIWA": false, "DogeEVM": true, "BTC": true, "Starknet": false, "kwCore_打新": false, "kwCore_挖矿": false, "kwCore_台子/Meme": false, "kwCore_CAS20": true, "kwCore_GO盘": false, "kwCore_Elysium": false}
- keywordPromoted=8 nonNft=4 | keywordSentToDs=2 | nonKwSentToDs=10 (probed=19)
- admissionRuleApplied: true
- enforceAdmissionAfterDs: true (overrides=0)
- dsNote: deepseek-flash(thinking=True) ok n=10 ; deepseek-flash(thinking=True) ok n=12 | dsFallback=false
- docsSynced: true (candidates=355, bytes=2873636)

## 新收录 (3 张)

- fourhead｜Fourhead｜@_FOURHEAD｜打新｜focus:false｜links.x=https://x.com/_FOURHEAD｜2026-12-14 新建的极早期官号，12-22 官号自发预告 777 个 BNB Chain 动画 troll NFT 即将到来并挂独立官网，尚未开盘仍可参与。
- eloryai｜Elory｜@EloryAI｜打新｜focus:false｜links.x=https://x.com/EloryAI｜2026-12-04 建号的极早期官号，官方简介自述「Coming soon...」，Discord #alpha-1 捕获，尚未开盘仍可参与。
- trenchesrune｜Trenches｜@TrenchesRune｜台子/Meme｜focus:false｜links.x=https://x.com/TrenchesRune｜官号 12-22 宣布 TRENCHES 比特币 Runes 名字市场正式开放，580 个 OG 名字可买可挂、0% 手续费，极早期且仍可参与。

## 观察 / 拒绝

- watch (2): @kitto_fi（命中基础设施/Marketplace 规则兜底转 watch | DS原判: 12-20 建号的极早期官号，官网 kitto.finance 已上线、自述 Coming soon on Robinhood，属可参与的早期首发项目。）, @voutwallet（比特币 RGB 钱包官号已上线 RGB 资产 Launchpad（可自主发币/开交易），但账号 2023 年、产品成熟且自身无 mint/代币动作，不属极早期打新。）
- reject (15): @SpaceSRM（太空遮阳伞科研倡议组织，内容全部为太阳帆科普与年度进展，无代币、无打新/预售动作。）, @0xWhyNotOwen（个人 KOL/alpha hunter 账号，内容是分发他人免费 mint 的 GTD/白名单与抽奖，不是项目官号。）, @bigsnow_o（个人交易/营销 KOL 号，以转发与 NFT 抽奖拉新并导流 t.me 群，非项目官号。）, @chilipunks（2023 年成立的 Robinhood NFT 项目，已上 OpenSea 并有二级交易与持币抽奖，属已上线老项目。）, @meowi_org（Solana 上 $MEOWI 已发币上线（pump.fun 合约、已创 ATH），属已上线 Meme，非极早期未开盘。）, @banthropicz（Solana 上 $BANTHROPIC 已发币上线并上了 dexscreener，属已开盘 Meme，非极早期。）, @hie_crypto（个人日文 KOL 号，在宣传喊单他人 Meme「$総」，非项目官方推特。）, @kitto_fi（定位 AI 经济金融基础设施（身份/钱包/支付/资本），产品 kitto.finance 已上线，属基础设施类不收。）, @SpaceSRM（太空太阳伞科研/科普机构（2023 年老号），内容为论文与年度更新，无任何加密打新动作。）, @0xWhyNotOwen（个人 alpha hunter/KOL 号（同时是 CaffeineWeb3 创始人），发第三方 NFT 抽奖与信息整理，非项目官号。）, @bigsnow_o（个人交易员/NFT 营销号，仅转推他人项目与抽奖活动，非项目官号。）, @chilipunks（ChiliPunks 为 2023 年已上线并在 OpenSea 交易的 Robinhood NFT 老项目，本轮无新 mint/首发。）, @meowi_org（$MEOWI 已在 Solana 发币上线、上 DexScreener 并有 ATH 报价，属已发币项目不收。）, @banthropicz（$BANTHROPIC 已在 Solana 发币并上 DexScreener 交易，属已上线 meme。）, @hie_crypto（个人日文 KOL 号，讨论他人已发币的 $総 猫 meme，非项目官号。）
- 404/失效 (0): 无
- 软债探测：{"canton": 200, "glaze": 429, "tokenworks": 200}
- 下一轮轮换 (R3338)：ufNext=2747, mentionsNext=['DogeEVM', 'LayerZero', 'BTC'], mentionsNextRest=['GO盘']
