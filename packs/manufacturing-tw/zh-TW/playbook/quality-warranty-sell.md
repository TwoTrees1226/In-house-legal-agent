---
file: playbook/quality-warranty-sell
contract_type: 品質協議、保固、召回與批量不良
posture: sell
decision_type: sell.quality_agreement
pack: manufacturing-tw@0.1.0
language: zh-TW
written_by: Claude（AI）
---

# Playbook：品質協議與保固（賣方）

**什麼時候用：** 客戶要你簽「品質保證協議書」「供應商品質手冊」「保固協議」，或框架合約裡有品質與召回章節。大廠通常由品保部門發出，採購不太看，業務更不看，但**錢最多的索賠都在這裡**。

**第一件事：** 這份文件常常由品保人員對品保人員簽，卻約定了金額龐大的賠償。依本包權限表，它走 `sell.quality_agreement`，金額大時需要總經理。

**所有列都是 `state: template`。**

---

### QA-SLA-01 · 進料檢驗與視為驗收
- dimension: 服務交付（SLA，品質）
- position: 客戶應於收貨後 [填寫：10] 個工作日內完成進料檢驗，發現瑕疵應即書面通知；逾期未通知者視為驗收合格，但依通常檢查不能發見的瑕疵除外。
- fallback: 檢驗期延長為 20 個工作日；抽樣標準依雙方同意的 AQL。
- walk_away: 客戶不負檢驗義務、任何時候發現瑕疵都可以退貨索賠，且明文排除民法 §356。
- why: 民法 §356 要求買受人從速檢查、發現瑕疵應即通知，怠於通知者，除依通常檢查不能發見的瑕疵外，視為承認受領之物。**這是賣方最重要的法定保護**，大廠合約常常用一句話把它拿掉。
- law: TW-318
- state: template · source: manufacturing-tw@0.1.0 · approved_by: — · date: —

### QA-LIA-01 · 保固期間與內容
- dimension: 責任與補償（LIA）
- position: 保固期間自交貨日起 [填寫：12] 個月；保固內容為修補、換貨或退款，由我方選擇；這是客戶就品質瑕疵的**唯一**救濟。
- fallback: 保固 24 個月，或自客戶的產品出貨起 [填寫：12] 個月、但自我方交貨起不超過 [填寫：30] 個月。
- walk_away: 保固期間與客戶對終端客戶的保固相同、沒有上限；或保固之外仍可請求一切損害。
- why: 沒有約定時，瑕疵擔保請求權於通知後 6 個月內不行使、或自交付起 5 年而消滅（民法 §365）。約定明確的保固期與救濟方式，才知道曝險有多長。出賣人故意不告知瑕疵時，免除或限制擔保的特約無效（民法 §366），所以不要寫成「一律不負責」。
- law: TW-319
- state: template · source: manufacturing-tw@0.1.0 · approved_by: — · date: —

### QA-REF-01 · 批量不良（epidemic failure）
- dimension: 退款、扣款、違約金（REF）
- position: 「批量不良」指同一根本原因、同一批次、在交貨後 [填寫：12] 個月內不良率超過 [填寫：2]%，且經雙方共同分析確認。成立時，我方負擔該批次的修補或換貨費用，以及合理的重工人工費，總額以該批次貨款的 [填寫：100]% 為上限。
- fallback: 上限為該批次貨款的 200%；客戶產線的拆裝費用納入但仍在上限內。
- walk_away: 沒有定義、由客戶單方認定，且費用包括客戶的召回、終端客戶索賠、商譽損失，沒有上限。→ R1、S1
- why: 批量不良條款是品質協議裡曝險最大的一條。沒有定義和上限，單一個根本原因就可以讓你賠上好幾年的利潤。
- law: TW-05 · TW-309
- state: template · source: manufacturing-tw@0.1.0 · approved_by: — · date: —

### QA-LIA-02 · 召回費用分攤
- dimension: LIA · 合規（COMP）
- position: 召回費用依各方造成的原因比例分攤；我方分攤額以 [填寫：該產品過去 12 個月貨款] 為上限。客戶決定召回前應通知我方並提供分析資料。
- fallback: 上限為過去 24 個月貨款；客戶未經通知自行決定的召回，我方只負擔經確認歸責於我方的部分。
- walk_away: 不論原因，召回費用全部由我方負擔，沒有上限。→ R1、S2、E5
- why: 企業經營者有事實足認商品有危害消費者安全與健康之虞時，應即回收（消保法 §10），這是對外的法定義務。對內，要依誰造成的來分。
- law: TW-330
- state: template · source: manufacturing-tw@0.1.0 · approved_by: — · date: —

### QA-REF-02 · PPM 目標與品質扣款
- dimension: REF
- position: 不良率目標（PPM）作為改善指標，未達成時啟動 8D 改善流程，不直接扣款。
- fallback: 連續 [填寫：3] 個月未達成時，扣款以當月貨款的 [填寫：1]% 為上限，且扣款前提供計算明細。
- walk_away: 每超過目標一個 PPM 就按件計罰，沒有上限，且可以直接從貨款扣抵。
- why: 品質目標是管理工具，不該變成第二套違約金。
- law: TW-309
- state: template · source: manufacturing-tw@0.1.0 · approved_by: — · date: —

### QA-CHG-01 · 變更通知（PCN）
- dimension: 變更控制（CHG）
- position: 我方變更原物料、製程、生產地點時，於 [填寫：30] 日前書面通知客戶；客戶在 [填寫：15] 日內未異議視為同意。
- fallback: 重大變更（影響外型、功能、可靠度）須客戶書面核准；其他變更通知即可。
- walk_away: 任何變更（包括次階供應商）都要客戶書面核准，客戶沒有期限、可以不回覆。
- why: 客戶要知道變更是合理的；但沒有期限的核准權，等於讓客戶決定你什麼時候可以換供應商、降成本。
- law: —
- state: template · source: manufacturing-tw@0.1.0 · approved_by: — · date: —

### QA-AUD-01 · 客戶稽核
- dimension: 稽核（AUD）
- position: 每年至多一次到廠稽核，[填寫：15] 個工作日前通知，稽核範圍限於客戶產品的生產線與品質紀錄，不得接觸其他客戶的資料與製程。
- fallback: 發生重大品質事件時可增加一次，5 個工作日前通知。
- walk_away: 不預告稽核、可以帶第三方（包括客戶的其他供應商）入廠、可以拍照或複製製程文件。→ R2
- why: 稽核是讓客戶放心的工具，也可能是技術外流的入口。
- law: TW-28
- state: template · source: manufacturing-tw@0.1.0 · approved_by: — · date: —

### QA-COMP-01 · 合規聲明（RoHS、REACH、衝突礦產、碳排）
- dimension: 合規（COMP）
- position: 我方依上游供應商提供的文件出具聲明，以「據我方所知，依供應商提供之資料」為範圍；上游資料不實時，我方協助客戶向上游追償。
- fallback: 對我方自行選用的料件做保證；客戶指定料依指定供應商的文件。
- walk_away: 無條件保證整個供應鏈符合各國法規，並對罰款與召回負全部責任。→ S2
- why: 你能控制的只有你拿到的文件。保證你看不到的東西，是在承擔你沒辦法管理的風險。簽之前，先確認上游的對應文件真的在手上。
- law: —
- state: template · source: manufacturing-tw@0.1.0 · approved_by: — · date: —

---

*本檔由 AI 撰寫，不是法律意見。立場是建議起點，必須由公司有權限的人核准後才算數。*
