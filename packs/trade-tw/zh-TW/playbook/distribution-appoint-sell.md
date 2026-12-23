---
file: playbook/distribution-appoint-sell
contract_type: 指定海外經銷商、代理商、佣金代理
posture: sell
decision_type: sell.channel.appoint
pack: trade-tw@0.1.0
language: zh-TW
---

# Playbook：指定經銷商與代理商（供應方）

這是貿易商**把自己的產品或代理的品牌交給別人賣**。風險不在單筆交易，而在**關係本身**：給錯獨家、綁住自己、想換人時才發現要賠錢。

先分清楚對方是哪一種，三者的法律效果不同：

| 角色 | 誰買貨、誰承擔庫存 | 誰跟終端客戶簽約 | 常見風險 |
|---|---|---|---|
| 經銷商（distributor） | 經銷商向我方買斷 | 經銷商 | 獨家與最低採購、轉售價格限制 |
| 代理商（agent） | 我方 | 我方（代理商以我方名義） | 代理商替我方承諾了我們不知道的事；終止補償 |
| 佣金代理、介紹人（finder） | 我方 | 我方 | 佣金範圍不清；付佣金給無關的第三方帳戶 |

**所有列都是 `state: template`。**

---

### DSA-TERR-01 · 地區與獨家
- dimension: TERM
- position: 非獨家；地區寫明國家清單；我方保留直接銷售給 [填寫：大客戶、政府、線上通路] 的權利。
- fallback: 獨家，但以達成 DSA-MIN-01 的最低採購量為條件；未達成時，我方可以改為非獨家或終止，不必賠償。獨家期間不超過 R3 的上限。
- walk_away: 無條件獨家、期間超過 R3 上限、或同時限制我方在其他地區的銷售。→ R3
- mirror: DTK-EXCL-01
- why: 獨家是我們手上最有價值的籌碼。沒有最低採購量撐著，獨家只是把市場鎖給一個不努力的人。
- law: TW-29
- state: template · source: trade-tw@0.1.0 · approved_by: — · date: —

### DSA-MIN-01 · 最低採購量與績效
- dimension: TERM
- position: 每年最低採購金額 [填寫]；未達 [填寫：80]% 時，我方可以取消獨家或終止。
- fallback: 第一年不設最低量，第二年起適用。
- walk_away: —
- mirror: DTK-MIN-01
- why: 這是 DSA-TERR-01 的另一半。
- law: —
- state: template · source: trade-tw@0.1.0 · approved_by: — · date: —

### DSA-PRICE-01 · 轉售價格
- dimension: PRICE
- position: 我方可以**建議**零售價；不約定經銷商必須以某個價格轉售，也不在經銷商降價時停止供貨或施壓。
- fallback: —
- walk_away: 合約寫「經銷商不得低於某價格銷售」，而目的地或台灣法律禁止限制轉售價格。
- mirror: DTK-PRICE-01
- why: 公平交易法 §19 原則上禁止事業限制交易相對人轉售商品的價格（有正當理由者除外）；許多國家也有相同規定。這一條寫錯，罰的是我們。
- law: TW-123
- state: template · source: trade-tw@0.1.0 · approved_by: — · date: —

### DSA-TM-01 · 商標、品牌與當地登記
- dimension: IP
- position: 商標權屬我方或品牌方；經銷商只能在合約期間、在地區內使用；**經銷商不得以自己名義在當地申請相同或近似的商標、網域、社群帳號**；當地產品登記、許可證以我方或我方指定的人名義申請；合約終止時，經銷商在 [填寫：30] 日內移轉一切登記與帳號。
- fallback: 當地法規要求登記在當地公司名下時，另簽協議，約定經銷商以受託人身分持有，終止時無條件移轉。
- walk_away: 當地商標或許可證以經銷商名義登記，而沒有移轉約定。→ R2
- mirror: DTK-TM-01
- why: 這是指定經銷商最常見的災難：商標被經銷商搶先註冊，或者產品許可證在經銷商手上，換人時新經銷商進不了口。先在當地註冊商標，再談經銷。
- law: TW-108 · TW-125
- state: template · source: trade-tw@0.1.0 · approved_by: — · date: —

### DSA-TERM-01 · 期間、終止與終止後的補償
- dimension: TERM
- position: 定期 [填寫：1–2] 年，不自動續約或自動續約一次；任一方 [填寫：90] 日前通知可以不續約，**不必支付任何補償**；終止後經銷商可以在 [填寫：90] 日內賣完庫存，或由我方以進價買回可銷售庫存。
- fallback: 有正當理由終止時不必補償；無理由提前終止時，補償以過去 [填寫：6] 個月的平均毛利為上限。
- walk_away: 終止要付「商譽補償」而沒有上限，或準據法是對代理商有強制補償規定的國家，卻沒有評估金額。→ R1、R3
- mirror: OEM-EOL-01
- why: 台灣民法的代辦商（§558 以下）規定，未定期限者可以隨時終止，但應於三個月前通知（§561），沒有強制的商譽補償。**歐盟商務代理人指令（86/653/EEC）第 17 條**則要求代理關係結束時給代理人補償或賠償，而且不能事先排除；中東等地也有類似規定。指定歐盟或中東的代理商之前，先知道最壞情況要付多少。
- law: TW-122 · TW-124
- state: template · source: trade-tw@0.1.0 · approved_by: — · date: —

### DSA-AGENT-01 · 代理商的權限
- dimension: LIA
- position: 代理商只能招攬、轉介；**沒有權限以我方名義簽約、收款、變更價格或承諾規格**；每一筆交易由我方確認。
- fallback: 在 [填寫：金額] 以下、使用我方標準條件的訂單，代理商可以代為接受。
- walk_away: 代理商可以概括代表我方簽約。
- mirror: —
- why: 代理商對外的承諾，可能就是我方的承諾。代理權的範圍要寫清楚，並讓買方知道。
- law: TW-122
- state: template · source: trade-tw@0.1.0 · approved_by: — · date: —

### DSA-COMM-01 · 佣金與付款對象
- dimension: PAY
- position: 佣金只在我方**實際收到貨款後**才產生；只付到代理商本人在其所在國開立的帳戶；不付現金，不付給第三人或第三國帳戶；代理商保證不把佣金的任何部分交給買方的員工或公務員。
- fallback: —
- walk_away: 要求把佣金付到與代理商無關的第三人、第三國帳戶，或要求以現金支付。→ S2
- mirror: —
- why: 佣金付到第三國帳戶，是賄賂和洗錢最常見的樣子。一筆不尋常的付款指示，要先停下來。
- law: TW-112
- state: template · source: trade-tw@0.1.0 · approved_by: — · date: —

### DSA-COMP-01 · 出口管制與再出口
- dimension: COMP
- position: 經銷商遵守台灣與目的地的出口管制與制裁規定；**不得把產品轉售到地區以外、或轉售給受制裁的人**；我方要求時提供最終用途與最終使用者資訊。
- fallback: —
- walk_away: 經銷商拒絕任何再出口限制，而產品屬於戰略性高科技貨品或可能用於軍事用途。→ S1
- mirror: EXP-COMP-01
- why: 經銷商轉出口到受管制的地方，我們可能也要負責（貿易法 §27）。
- law: TW-110 · TW-112
- state: template · source: trade-tw@0.1.0 · approved_by: — · date: —

### DSA-STOCK-01 · 庫存、保固與退貨
- dimension: SLA
- position: 經銷商買斷的貨，除瑕疵外不接受退貨；瑕疵依 EXP-WAR-01 處理；經銷商自行對終端客戶提供的額外保固，由經銷商自負。
- fallback: 新產品上市的第一批，接受 [填寫：10]% 的換貨。
- walk_away: 經銷商可以無條件退回未售出的貨（實質上是寄賣）。
- mirror: DTK-STOCK-01
- why: 無條件退貨等於我方承擔所有庫存風險，卻沒有寄賣的控制權。
- law: TW-101
- state: template · source: trade-tw@0.1.0 · approved_by: — · date: —

---

## 什麼時候一定要送法務窗口

- 給任何獨家；
- 對方要求終止補償，或代理商在歐盟、中東、拉丁美洲；
- 當地商標或許可證要登記在對方名下；
- 佣金付款對象或方式不尋常。

---

*本檔由 AI 撰寫，不構成法律意見。*
