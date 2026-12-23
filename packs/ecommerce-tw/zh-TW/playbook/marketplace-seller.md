---
file: playbook/marketplace-seller
contract_type: 電商平台賣家條款
posture: buy
decision_type: platform.join
pack: ecommerce-tw@0.1.0
language: zh-TW
public_model: 無。主管機關沒有公告平台對賣家的定型化契約範本；平台對消費者的部分仍受網路交易應記載事項規範（EC-07）
written_by: Claude (AI)
---

# Playbook：電商平台賣家條款

蝦皮、momo、PChome、酷澎、Yahoo 等平台的賣家條款，幾乎都是點選同意、不能改、平台可以單方修改。所以這份 playbook 的問題不是「怎麼改條款」，而是：

1. **要不要加入**（以及要把多少營收放在這個平台上）；
2. **加入後，內部要盯什麼**，免得被停權、被扣款或被改費率時才發現。

**兩個常被誤會的地方：**

- 在平台上賣東西，對消費者的賣方通常是**我們**，不是平台。七日解除權、商品標示、廣告責任都在我們身上。
- 平台的退貨規則常常比法律寬（例如較長鑑賞期、先退款後退貨）。加入就等於接受，這是成本，要算進毛利。

**每一列都是 `state: template`。**

---

### MKT-DEP-01 · 營收集中度
- dimension: TERM
- position: 單一平台營收不超過總營收 [填寫：建議 40]%；超過時，執行長每季檢視一次備援通路。
- fallback: 超過上限時，至少維持自有官網可正常接單、會員可轉移。
- walk_away: 主要營收平台要求獨家上架或不得自建官網。→ R3
- why: 平台可以單方改費率、改演算法、停權。依賴越深，談判力越低，這是商業風險而不是法律風險，但它決定了其他條款你能不能接受。
- law: —
- state: template · source: ecommerce-tw@0.1.0 · approved_by: — · date: —

### MKT-FEE-01 · 費率與單方修改
- dimension: PRICE
- position: 加入前把所有費用（成交手續費、金流費、活動費、廣告、物流補貼）算成一個有效費率；指定一人每季看一次平台公告與賣家中心通知。
- fallback: 平台條款可單方修改時，依 `reserved.toml` 的 `platform_terms_carve_out` 留一筆 X1 承擔紀錄，不觸發 R3。
- walk_away: 費率可以不經通知、立即生效地調整，且沒有退出權，同時這個平台占營收過半。→ R3
- why: 沒人盯公告，等於讓平台替你決定毛利。
- law: EC-40
- state: template · source: ecommerce-tw@0.1.0 · approved_by: — · date: —

### MKT-PAY-01 · 撥款、保留款與扣款
- dimension: PAY
- position: 確認撥款週期、可扣留款項的情形、保留款的比例與釋放期限、平台可以從撥款中扣抵哪些費用或罰款。
- fallback: 保留款有上限、有釋放期限，並在每期撥款明細列出。
- walk_away: 平台可無限期扣留撥款，或扣留比例沒有上限。→ R1
- why: 被扣住的撥款就是被凍結的營運資金；條款寫得不清楚，出事時只能等。
- law: EC-40
- state: template · source: ecommerce-tw@0.1.0 · approved_by: — · date: —

### MKT-SUS-01 · 停權、下架與申訴
- dimension: TERM
- position: 讀清楚哪些違規會停權、有沒有申訴程序與期限、停權期間訂單與撥款怎麼處理。
- fallback: 內部建立「被下架時 24 小時內」的處理流程：誰收通知、誰申訴、誰通知客戶。
- walk_away: —
- why: 停權通常沒有事前通知；有流程才不會錯過申訴期限。
- law: —
- state: template · source: ecommerce-tw@0.1.0 · approved_by: — · date: —

### MKT-DATA-01 · 買家資料
- dimension: COMP
- position: 平台提供的買家資料只用於該筆訂單的出貨與客服；不匯入自己的行銷名單。
- fallback: 想經營會員，在包裹內放邀請，讓消費者自己到官網註冊並同意。
- walk_away: 把平台買家資料匯出做簡訊或電子報行銷。→ R2
- why: 平台規則通常禁止，個資法第 20 條也不允許超出目的利用（EC-20）。
- law: EC-20
- state: template · source: ecommerce-tw@0.1.0 · approved_by: — · date: —

### MKT-PAR-01 · 最低價與價格一致
- dimension: PRICE
- position: 不接受「其他通路售價不得低於本平台」的條款。
- fallback: 只接受特定活動期間、特定商品的價格承諾，並寫明期間。
- walk_away: 全品項、無期限的最低價保證。→ R3
- why: 最低價保證讓你在所有通路的定價都被一個平台綁住；這類條款也可能引起公平法上的疑慮（EC-30 · `jurisdictions/TW.md` 備註）。
- law: EC-30
- state: template · source: ecommerce-tw@0.1.0 · approved_by: — · date: —

### MKT-IND-01 · 對平台的賠償
- dimension: LIA
- position: 我方只就自己的商品與自己的內容（商品頁、圖片）對平台負責。
- fallback: 接受平台標準的補償條款，但確認有產品責任險涵蓋。
- walk_away: 我方須賠償平台「一切損失」，包括平台自己的過失。→ R1
- why: 不能改的條款也要知道自己承擔多少，產品責任險是唯一能控管的地方。
- law: EC-13
- state: template · source: ecommerce-tw@0.1.0 · approved_by: — · date: —

### MKT-IP-01 · 侵權檢舉
- dimension: IP
- position: 上架前確認商標、圖片、商品照片都有權利；收到檢舉時當天轉給法務窗口。
- fallback: —
- walk_away: 使用他人商品圖或品牌名稱導流。
- why: 侵權檢舉會直接下架，重複被檢舉會停權。
- law: —
- state: template · source: ecommerce-tw@0.1.0 · approved_by: — · date: —

### MKT-LAW-01 · 準據法與管轄
- dimension: LAW
- position: 台灣平台通常約定中華民國法律與台灣法院。
- fallback: 外國平台以外國法為準時，依 R4 的點選同意例外處理：由法務窗口留 X1 紀錄。
- walk_away: 外國法、外國仲裁，且平台占營收過半。→ R4
- why: 爭議時，你要到哪裡告、花多少錢，決定了條款對你有沒有用。
- law: EC-45
- state: template · source: ecommerce-tw@0.1.0 · approved_by: — · date: —
