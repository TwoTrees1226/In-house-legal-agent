---
file: playbook/nda-noncircumvention
contract_type: 保密協議與不繞道協議（NCNDA）
posture: both
decision_type: nda.mutual_our_paper / nda.other
pack: trade-tw@0.1.0
language: zh-TW
---

# Playbook：保密與不繞道

貿易商要保護的，主要不是技術，而是**誰是供應商、誰是買方、價格多少**。這些資訊一旦給出去，買方可以直接找工廠，工廠可以直接找買方。所以貿易業的保密協議通常要加上「不繞道」（non-circumvention）。

先講不繞道的現實：**它很難執行**。要證明對方是因為我們才認識、而且故意避開我們，非常困難。所以這份 playbook 的建議是：把不繞道當作嚇阻，真正的保護靠**資訊揭露的順序**（先簽、再給名字；出貨文件上不顯示原始供應商）。

**所有列都是 `state: template`。**

---

### NDA-TYPE-01 · 用哪一種
- dimension: CONF
- position: 用我方的雙向保密協議（含不繞道條款）；雙向、內容沒有修改時，是 `nda.mutual_our_paper`，業務主管可以核准。
- fallback: 對方的格式，比對 NDA-DIR-01 到 NDA-LAW-01 後，送 `nda.other`。
- walk_away: —
- mirror: —
- why: 用自己的格式，每次只需要檢查「有沒有改」。
- law: TW-28
- state: template · source: trade-tw@0.1.0 · approved_by: — · date: —

### NDA-DIR-01 · 單向或雙向
- dimension: CONF
- position: 雙向。
- fallback: 只有對方揭露時，接受單向（我方為收受方），但檢查 NDA-TERM-01 與 NDA-DEF-01 是否合理。
- walk_away: 我方要揭露客戶或供應商名單，卻只簽了保護對方的單向協議。
- mirror: —
- why: 貿易中雙方都會揭露名單與價格。
- law: TW-28
- state: template · source: trade-tw@0.1.0 · approved_by: — · date: —

### NDA-NC-01 · 不繞道
- dimension: CONF
- position: 在協議期間及結束後 [填寫：24] 個月內，收受方不得直接或間接與揭露方介紹的供應商或客戶（以書面列出的名單為準）進行交易，除非經揭露方書面同意，或能證明在揭露前已有往來。
- fallback: 違反時，支付揭露方原本可以取得的佣金或利潤（以前 [填寫：12] 個月的交易為計算基礎），而不是固定的違約金。
- walk_away: 名單沒有書面列出，或「間接」的定義寬到包括對方所有關係企業與所有產品。
- mirror: OEM-NC-01
- why: 不繞道條款的執行難度在於舉證；書面名單是唯一可靠的證據。限制期間過長或範圍過廣，可能被認為不合理而無效或被酌減。
- law: TW-04 · TW-28
- state: template · source: trade-tw@0.1.0 · approved_by: — · date: —

### NDA-DEF-01 · 機密資訊的定義
- dimension: CONF
- position: 包括供應商與客戶的身分、聯絡方式、價格、條件、規格；不論是否標示「機密」。
- fallback: 書面資訊要標示「機密」；口頭揭露的，在 [填寫：30] 日內以書面確認。
- walk_away: —
- mirror: —
- why: 貿易中的機密資訊大多在電子郵件與訊息中流動，很少有人逐一標示。
- law: TW-28
- state: template · source: trade-tw@0.1.0 · approved_by: — · date: —

### NDA-TERM-01 · 期間
- dimension: TERM
- position: 協議期間 [填寫：2] 年；保密義務在協議結束後持續 [填寫：3] 年；營業秘密在其仍屬營業秘密期間持續保護。
- fallback: 保密義務在結束後持續 2 年。
- walk_away: 永久保密義務，而對方是我們的潛在競爭者。
- mirror: —
- why: 期間合理，才容易被法院或仲裁庭接受。
- law: TW-28
- state: template · source: trade-tw@0.1.0 · approved_by: — · date: —

### NDA-MEAS-01 · 合理保密措施（我們自己要做的）
- dimension: CONF
- position: 公司內部：供應商與客戶名單、價格表放在有權限控管的資料夾；報價與名單外寄時標示「機密」；員工到職簽保密切結；離職時收回帳號與資料。
- fallback: —
- walk_away: —
- mirror: —
- why: 營業秘密法 §2 要求「所有人已採取合理之保密措施」，資訊才算營業秘密。如果公司自己都沒有保護，合約寫得再好，法律上也可能不算營業秘密。智慧財產局的「營業秘密保護實務教戰手冊」有中小企業可以直接照做的清單。
- law: TW-28
- state: template · source: trade-tw@0.1.0 · approved_by: — · date: —

### NDA-LAW-01 · 準據法與爭議解決
- dimension: LAW
- position: 台灣法；中華民國仲裁協會台北仲裁，可以向法院聲請定暫時狀態處分。
- fallback: 對方所在地的仲裁。
- walk_away: 對方所在國法院專屬管轄，而我方是最可能需要提告的一方。→ R4
- mirror: EXP-DISP-01
- why: 違反保密或繞道時，我們是原告。
- law: TW-21 · TW-119
- state: template · source: trade-tw@0.1.0 · approved_by: — · date: —

---

## 資訊揭露的順序（比合約更有用）

1. 簽保密與不繞道協議之前，只說產品與規格，不說供應商或客戶的名字；
2. 簽約後，在協議附件列出這次要揭露的名單；
3. 出貨文件（提單、裝箱單、產地證明）上的出口人、收貨人，在可行的範圍內用我方名義（例如三角貿易）；
4. 工廠與買方之間的直接聯絡，由我方安排並副本給我方。

---

*本檔由 AI 撰寫，不構成法律意見。*
