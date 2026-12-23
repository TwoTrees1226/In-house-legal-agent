---
file: playbook/payment-logistics-buy
contract_type: 金流與物流、倉儲、代出貨
posture: buy
decision_type: buy.payment / buy.logistics
pack: ecommerce-tw@0.1.0
language: zh-TW
public_model: 第三方支付服務定型化契約應記載及不得記載事項（EC-16）與電子支付機構業務定型化契約應記載及不得記載事項（EC-17）規範的是業者對消費者付款人的條款，不是對商店的條款，只能作為參考；物流與倉儲沒有找到主管機關公告的商店版範本
written_by: Claude (AI)
---

# Playbook：金流、物流、倉儲、代出貨

這兩類合約決定**錢什麼時候進來**和**貨在哪裡會不見**。它們通常是服務商的標準條款，小公司能談的有限，所以重點是：先看懂，再決定要不要多買保險或換一家。

**每一列都是 `state: template`。**

## 金流（第三方支付、信用卡收單、先買後付）

### PSP-SET-01 · 撥款週期與保留款
- dimension: PAY
- position: 撥款週期不超過 [填寫：建議 T+7]；保留款（rolling reserve）比例不超過 [填寫：建議 5]%，並在 [填寫：建議 90] 天內釋放。
- fallback: 新商店第一季較高的保留款，三個月後依實際拒付率調降。
- walk_away: 保留款沒有上限或沒有釋放期限；服務商可任意延長撥款。→ R1
- why: 保留款就是被凍結的營運資金，大檔期前尤其致命。
- law: EC-40
- state: template · source: ecommerce-tw@0.1.0 · approved_by: — · date: —

### PSP-CB-01 · 拒付（chargeback）與詐騙交易
- dimension: REF
- position: 我方只負擔已出貨、可提出出貨與簽收證明而仍被拒付的損失；服務商提供 3D 驗證與風控工具。
- fallback: 接受拒付由我方負擔，但服務商須在 [填寫：7] 日內通知並給我方舉證機會。
- walk_away: 拒付一律由我方負擔，且服務商可從任何款項扣抵、不需通知。
- why: 詐騙盜刷的損失最後常落在商店身上，舉證期限錯過就沒救。
- law: —
- state: template · source: ecommerce-tw@0.1.0 · approved_by: — · date: —

### PSP-CARD-01 · 卡號與付款資料
- dimension: COMP
- position: 我方系統不儲存完整卡號與安全碼，由金流服務商處理。
- fallback: —
- walk_away: 為了「方便退款」把卡號存在自己的資料庫或試算表。
- why: 一旦外洩，責任與通報義務都在我方（`privacy-notice.md` PRV-SEC-01）。
- law: EC-20
- state: template · source: ecommerce-tw@0.1.0 · approved_by: — · date: —

### PSP-TERM-01 · 終止與退場
- dimension: TERM
- position: 任一方可提前 [填寫：30] 日通知終止；終止後保留款與未撥款項在 [填寫：90] 日內結清。
- fallback: —
- walk_away: 服務商可立即終止並扣留所有款項至其認為適當時。→ R1
- why: 換金流是常有的事，退場條款決定換的時候卡住多少錢。
- law: —
- state: template · source: ecommerce-tw@0.1.0 · approved_by: — · date: —

### PSP-LIC-01 · 服務商的資格
- dimension: COMP
- position: 確認服務商具備相應資格（電子支付機構許可，或依規定登記的第三方支付服務業者），代收款項有信託或保證。
- fallback: —
- walk_away: 由個人或未登記的業者代收貨款。
- why: 代收的錢若沒有保障，服務商出事時就是我們的應收帳款收不回來（EC-16、EC-17）。
- law: EC-16 · EC-17
- state: template · source: ecommerce-tw@0.1.0 · approved_by: — · date: —

## 物流、宅配、超商取貨、倉儲、代出貨（3PL）

### LOG-LOSS-01 · 貨物滅失與毀損
- dimension: LIA
- position: 物流業者對運送中的滅失、毀損、遲到負責，賠償以商品實際價值計，有單件上限時不低於 [填寫：新台幣 ____]。
- fallback: 接受單件賠償上限，但高單價商品另行保價或投保。
- walk_away: 物流業者對滅失一律不負責；或賠償以運費倍數計且我方無法保價。
- why: 民法對運送人的責任有規定，但貴重物品若未報明價值，運送人可能不負責任（EC-41）；標準條款常把賠償壓到很低。
- law: EC-41
- state: template · source: ecommerce-tw@0.1.0 · approved_by: — · date: —

### LOG-COD-01 · 代收貨款
- dimension: PAY
- position: 代收貨款在 [填寫：建議 7] 日內匯入，並提供每日對帳明細；物流業者保管期間的遺失由其負擔。
- fallback: —
- walk_away: 代收款項沒有匯款期限，或物流業者可從代收款中扣抵爭議費用。→ R1
- why: 貨到付款的錢在物流業者手上，等於我們借錢給它。
- law: EC-41
- state: template · source: ecommerce-tw@0.1.0 · approved_by: — · date: —

### LOG-WH-01 · 倉儲盤差與庫存所有權
- dimension: LIA
- position: 庫存所有權屬於我方；盤差超過 [填寫：建議 0.3]% 由倉儲業者以進貨成本賠償；我方可隨時盤點。
- fallback: 每季對帳一次，盤差在容許範圍內不賠償。
- walk_away: 倉儲業者可以因任何爭議扣留全部庫存。
- why: 合約結束時，倉儲業者若主張留置，旺季前的庫存會被卡住。
- law: EC-41
- state: template · source: ecommerce-tw@0.1.0 · approved_by: — · date: —

### LOG-SLA-01 · 出貨時效
- dimension: SLA
- position: 當日 [填寫：14:00] 前訂單當日出貨；錯發、漏發由業者負擔重寄與退回運費。
- fallback: 大檔期另訂時效。
- walk_away: 沒有任何時效承諾，也沒有錯發責任。
- why: 對消費者寫的出貨時間（`consumer-terms-sell.md` CON-DEL-01），要有物流合約撐住。
- law: —
- state: template · source: ecommerce-tw@0.1.0 · approved_by: — · date: —

### LOG-DATA-01 · 收件人資料
- dimension: COMP
- position: 物流業者只為配送使用收件人資料，合約結束後刪除。
- fallback: —
- walk_away: 物流業者可用收件人資料推廣自己的服務。→ R2
- why: 物流是受託處理我方個資的對象（`privacy-notice.md` PRV-VEND-01）。
- law: EC-20
- state: template · source: ecommerce-tw@0.1.0 · approved_by: — · date: —

### LOG-TERM-01 · 終止與交接
- dimension: TERM
- position: 終止時業者在 [填寫：14] 日內配合把庫存移交到我方指定地點，交接期間照常出貨。
- fallback: —
- walk_away: 終止後才結算、結算前不放貨。
- why: 換倉最怕的是兩邊都不出貨。
- law: —
- state: template · source: ecommerce-tw@0.1.0 · approved_by: — · date: —
