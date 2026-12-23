---
file: playbook/distribution-take-buy
contract_type: 取得國外品牌在台經銷或代理權
posture: buy
decision_type: buy.channel.take
pack: trade-tw@0.1.0
language: zh-TW
---

# Playbook：取得經銷或代理權（經銷方）

這是貿易商**拿到國外品牌的台灣代理**。品牌方的合約通常是它的格式，談判空間小，但有幾件事決定了這門生意能不能長久：**我們花錢建立的市場，品牌方能不能說收回就收回；被收回時，我們手上的庫存、登記與客戶怎麼辦。**

**所有列都是 `state: template`。**

---

### DTK-TERM-01 · 期間與終止
- dimension: TERM
- position: 初始期間至少 [填寫：3] 年（足以回收市場開發成本）；品牌方只能在我方重大違約且 [填寫：60] 日內未改善時終止；不續約要 [填寫：6–12] 個月前通知。
- fallback: 期間較短時，品牌方無理由不續約或終止，要買回我方庫存、補償已投入且未回收的市場開發費用（行銷、認證、登記）。
- walk_away: 品牌方可以 30 日通知、無理由終止，而我方要先投入大筆認證或登記費用。→ R3
- mirror: DSA-TERM-01
- why: 台灣法律沒有強制的經銷終止補償。能保護我們的，只有合約。
- law: TW-122
- state: template · source: trade-tw@0.1.0 · approved_by: — · date: —

### DTK-EXCL-01 · 獨家與品牌方直銷
- dimension: TERM
- position: 台灣（及 [填寫：其他地區]）獨家；品牌方不直接銷售、不另外指定經銷商、不透過跨境電商直接賣給台灣買方。
- fallback: 非獨家，但品牌方在台灣的直接銷售要支付我方 [填寫：%] 的佣金。
- walk_away: 我方要承擔最低採購量，卻沒有獨家。
- mirror: DSA-TERR-01
- why: 最低採購量是用獨家換來的；只給義務不給獨家，是單方面的風險。
- law: TW-29
- state: template · source: trade-tw@0.1.0 · approved_by: — · date: —

### DTK-MIN-01 · 最低採購量
- dimension: TERM
- position: 第一年不設；之後以前一年實際量的 [填寫：80]% 為基礎，雙方每年協商；未達成的唯一效果是品牌方可以取消獨家，**不是違約，不用賠償差額**。
- fallback: 固定最低量，但市場因法規、疫情、品牌方自己的供貨問題而下降時，相應調降。
- walk_away: 未達最低量要付「差額賠償」或「依未採購量計算的違約金」，金額超過 R3 的門檻。→ R3
- mirror: DSA-MIN-01
- why: 最低量變成「照付不議」，就是我們替品牌方承擔了市場風險。
- law: TW-04
- state: template · source: trade-tw@0.1.0 · approved_by: — · date: —

### DTK-TM-01 · 台灣的登記、許可證與帳號誰持有
- dimension: IP
- position: 品牌方負責台灣的商標註冊；以我方名義取得的產品登記、許可證、檢驗證明、進口文件，終止時品牌方或新代理商要**以合理對價**向我方取得，或由品牌方支付我方的申請成本。
- fallback: 登記一開始就以品牌方名義（或品牌方的台灣子公司）申請，我方只是代辦，代辦費用由品牌方支付。
- walk_away: 我方自費取得所有登記，終止時要無償移轉，且品牌方可以隨時終止。
- mirror: DSA-TM-01
- why: 對品牌方來說這是保護，對我們來說這是被終止時唯一的籌碼。兩邊都知道這件事，所以要在合約裡先講好。
- law: TW-107 · TW-125
- state: template · source: trade-tw@0.1.0 · approved_by: — · date: —

### DTK-PRICE-01 · 價格與轉售價格
- dimension: PRICE
- position: 進價調整要 [填寫：90] 日前通知，已確認的訂單不受影響；我方自行決定轉售價格。
- fallback: 品牌方提供建議售價，我方參考。
- walk_away: 品牌方規定最低轉售價格，並保留在我方降價時停止供貨的權利。
- mirror: DSA-PRICE-01
- why: 限制轉售價格在台灣原則上違法（公平法 §19），而且我們可能是被處罰或被要求配合的一方。這一條是保護雙方，不是讓步。
- law: TW-123
- state: template · source: trade-tw@0.1.0 · approved_by: — · date: —

### DTK-PL-01 · 產品責任、召回與品牌方的補償
- dimension: LIA
- position: 品牌方對產品的設計、製造、標示瑕疵負責，補償我方因此受到的第三人求償與召回費用；品牌方投保產品責任險，並把我方列為附加被保險人。
- fallback: 補償以品牌方產品責任保險保額為上限。
- walk_away: 品牌方不負產品責任，或要求我方補償品牌方。
- mirror: IMP-PL-01
- why: 在台灣，我們是輸入業者，消保法 §9 讓我們對消費者負與製造者相同的責任。
- law: TW-104 · TW-105 · TW-106
- state: template · source: trade-tw@0.1.0 · approved_by: — · date: —

### DTK-STOCK-01 · 終止後的庫存
- dimension: TERM
- position: 品牌方以我方進價（加運費與關稅）買回終止時所有可銷售的庫存；或我方可以在 [填寫：12] 個月內繼續銷售。
- fallback: 只買回最近 [填寫：6] 個月內進貨的庫存。
- walk_away: 終止後我方不得再銷售，品牌方也不買回。
- mirror: DSA-STOCK-01
- why: 庫存是終止時最大的實際損失。
- law: —
- state: template · source: trade-tw@0.1.0 · approved_by: — · date: —

### DTK-WAR-01 · 保固與售後服務
- dimension: SLA
- position: 品牌方提供的保固至少等於我方對台灣客戶提供的保固；保固期間的零件與更換品免費供應；我方代為處理的保固維修，品牌方支付工時費用。
- fallback: 品牌方提供零件，工時由我方負擔，計入進價。
- walk_away: 品牌方不提供保固零件，而我方對台灣消費者的保固責任無法排除。
- mirror: IMP-WAR-01
- why: 對台灣的消費者，保固責任在我方身上，不能用「這是國外品牌」免除。
- law: TW-101 · TW-02
- state: template · source: trade-tw@0.1.0 · approved_by: — · date: —

### DTK-LAW-01 · 準據法與爭議解決
- dimension: LAW
- position: 台灣法；中華民國仲裁協會台北仲裁。
- fallback: 品牌方所在國的法律，但在新加坡或香港仲裁。
- walk_away: 品牌方所在國法院專屬管轄，而終止補償、庫存買回等我方要主張的權利都在合約裡。→ R4
- mirror: —
- why: 取得代理權時，最可能需要追錢的是我們（買回庫存、補償費用），所以要選能在品牌方財產所在地執行的方式。
- law: TW-21 · TW-119 · TW-120
- state: template · source: trade-tw@0.1.0 · approved_by: — · date: —

---

*本檔由 AI 撰寫，不構成法律意見。*
