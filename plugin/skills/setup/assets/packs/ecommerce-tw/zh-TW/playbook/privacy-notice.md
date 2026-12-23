---
file: playbook/privacy-notice
contract_type: 隱私權告知與會員資料
posture: sell
decision_type: consumer.terms_change / legal.respond
pack: ecommerce-tw@0.1.0
language: zh-TW
public_model: 零售業等網路交易定型化契約應記載及不得記載事項 應記載第 11 點、不得記載第 1、2 點（EC-07）
written_by: Claude (AI)
---

# Playbook：隱私權告知與會員資料

電商握有的個資比多數中小企業都多：姓名、電話、地址、購買紀錄，有時還有生日、身形尺寸、膚質。這份 playbook 管三件事：**告知寫什麼、資料可以給誰、出事要通知誰**。

**主管機關正在交接。** 2025 年 11 月 11 日公布的個資法修正，把非公務機關的外洩通報改成向個人資料保護委員會通報，細節由子法訂定，施行日期由行政院定（EC-23）。在那之前，網路零售業者適用數位發展部 2023 年 10 月 12 日發布的數位經濟相關產業個資安全維護管理辦法（EC-21）。舊的經濟部「網際網路零售業個資辦法」已在 2023 年 11 月 21 日廢止（EC-22），網路上很多範本還在引用它。

**每一列都是 `state: template`。**

---

### PRV-NOTE-01 · 告知事項
- dimension: COMP
- position: 隱私權告知寫明：公司名稱、蒐集目的、個資類別、利用期間、地區、對象與方式、當事人權利與行使方式、不提供時對權益的影響。在會員註冊與結帳頁連結。
- fallback: —
- walk_away: 只寫「依法保護您的個資」而沒有上述項目。
- why: 個資法第 8 條的告知事項；不完整的告知會讓後續利用失去依據（EC-20）。
- law: EC-20
- state: template · source: ecommerce-tw@0.1.0 · approved_by: — · date: —

### PRV-MKT-01 · 行銷使用
- dimension: COMP
- position: 訂單資料用於履約；寄送電子報、簡訊、推播等行銷，以會員同意（單獨勾選）為依據。每一則行銷訊息都附免費退訂方式，退訂後停止。
- fallback: 對既有客戶寄送同類商品的資訊，仍提供第一次就能退訂的方式。
- walk_away: 結帳時預設勾選同意行銷；退訂要登入或付費；退訂後還繼續寄。
- why: 個資法第 20 條：當事人表示拒絕行銷時應停止；第一次行銷時應提供當事人表示拒絕的方式並支付費用（EC-20）。
- law: EC-20
- state: template · source: ecommerce-tw@0.1.0 · approved_by: — · date: —

### PRV-VEND-01 · 委託處理（物流、金流、雲端、客服系統）
- dimension: COMP
- position: 物流、金流、開店平台、客服系統是「受託處理」我方個資的對象；合約寫明只能為我方目的使用、安全措施、再委託限制、外洩通知、合約結束後刪除或返還。
- fallback: 對方只有標準條款時，確認其公開的隱私與安全文件涵蓋上述事項，並留存一份。
- walk_away: 對方保留把我方顧客資料用於自己行銷或分析的權利。→ R2
- why: 受託者處理個資時，委託機關（我方）應為適當監督，責任仍在我方（個資法第 4 條、施行細則，EC-20）。
- law: EC-20
- state: template · source: ecommerce-tw@0.1.0 · approved_by: — · date: —

### PRV-SHARE-01 · 提供給第三方（品牌合作、網紅、異業結盟）
- dimension: COMP
- position: 不提供。合作活動需要名單時，改由我方自己寄送，或由消費者在活動頁直接向合作方報名。
- fallback: 取得個別、明確的同意，載明提供對象與用途，並記錄。
- walk_away: 把會員名單、抽獎得主完整資料交給合作方而沒有同意。→ R2
- why: 超出原蒐集目的的利用，須符合個資法第 20 條的例外，最常用的就是當事人同意；網路交易應記載事項也禁止超出契約目的使用（不得記載 2）。
- law: EC-20 · EC-07
- state: template · source: ecommerce-tw@0.1.0 · approved_by: — · date: —

### PRV-XB-01 · 跨境傳輸
- dimension: COMP
- position: 列出資料存放與傳輸的國家（雲端、海外客服、跨境物流）；確認主管機關沒有限制傳輸到該地。
- fallback: —
- walk_away: 傳輸到公司沒評估過的地區。→ R2
- why: 中央目的事業主管機關可限制國際傳輸（個資法第 21 條，EC-20）。
- law: EC-20
- state: template · source: ecommerce-tw@0.1.0 · approved_by: — · date: —

### PRV-RIGHTS-01 · 當事人請求
- dimension: COMP
- position: 查詢、閱覽、複製在 15 日內回覆，必要時延長 15 日並通知；更正、補充、刪除、停止利用在 30 日內處理，必要時延長 30 日並通知。指定一個收件信箱。
- fallback: —
- walk_away: 要求當事人拋棄這些權利；或刪除帳號要寄紙本。
- why: 個資法第 3 條權利不得預先拋棄（也是不得記載第 1 點）；第 13 條的處理期限（EC-20）。
- law: EC-20 · EC-07
- state: template · source: ecommerce-tw@0.1.0 · approved_by: — · date: —

### PRV-RET-01 · 保存與刪除
- dimension: TERM
- position: 寫明各類資料的保存期間（訂單與發票依稅法保存；行銷名單至退訂；會員資料至刪除帳號後 [填寫] 個月），期滿刪除。
- fallback: —
- walk_away: 「永久保存」。
- why: 特定目的消失或期限屆滿應刪除（個資法第 11 條，EC-20）。
- law: EC-20
- state: template · source: ecommerce-tw@0.1.0 · approved_by: — · date: —

### PRV-SEC-01 · 安全維護計畫與外洩通報
- dimension: COMP
- position: 訂定個資安全維護計畫；發生外洩時：(1) 查明範圍並止血；(2) 以適當方式通知受影響的當事人；(3) 達到重大事故標準時，於發現後 72 小時內通報數位發展部（若向縣市主管機關通報，副知數位發展部）；(4) 留存紀錄。新法施行後改依個資會的規定。
- fallback: —
- walk_away: 等調查完才通知；或認為「我們沒違法」就不通知。
- why: 個資法第 12 條通知當事人；數位經濟相關產業個資辦法的 72 小時通報（EC-21）；2025 年修法明定不得以仍在調查為由延後通知（EC-23）。外洩一律觸發 E 條件（`personal_data_breach`）。
- law: EC-20 · EC-21 · EC-23
- state: template · source: ecommerce-tw@0.1.0 · approved_by: — · date: —

### PRV-TRK-01 · 追蹤碼、Cookie、廣告像素
- dimension: COMP
- position: 在隱私權告知中列出使用的追蹤工具類別與用途；提供關閉行銷追蹤的方式。
- fallback: —
- walk_away: 把可識別個人的資料（電子郵件、電話）未經處理就上傳給廣告平台作再行銷。→ R2
- why: 台灣沒有專門的 Cookie 法規，但能識別個人的資料仍是個資；上傳名單給廣告平台通常是「提供」而不只是委託（EC-20）。
- law: EC-20
- state: template · source: ecommerce-tw@0.1.0 · approved_by: — · date: —

### PRV-AI-01 · 把客戶資料放進 AI 工具
- dimension: COMP
- position: 只使用公司核准、合約寫明不以我方資料訓練模型的 AI 工具；貼入客服對話前去除姓名、電話、地址。
- fallback: —
- walk_away: 把訂單或會員資料匯出到個人帳號的 AI 工具。→ R2
- why: 這是委託處理還是提供給第三方，取決於工具的條款；不確定時就是 R2。
- law: EC-20
- state: template · source: ecommerce-tw@0.1.0 · approved_by: — · date: —
