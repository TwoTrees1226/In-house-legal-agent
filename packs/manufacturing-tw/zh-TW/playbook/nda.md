---
file: playbook/nda
contract_type: 保密合約（圖面、樣品、製程）
posture: mutual
decision_type: nda.mutual_our_paper / nda.other
pack: manufacturing-tw@0.1.0
language: zh-TW
written_by: Claude（AI）
---

# Playbook：保密合約（雙向）

**什麼時候用：** 客戶詢價時要給你圖面；你要把圖面給加工廠報價；供應商來看產線；兩家公司談合作開發。

**製造業的保密合約和軟體業最大的不同：** 要保護的東西是**實體的**（樣品、模具、治具）和**看得到的**（參觀產線時看到的製程）。所以要寫「不得還原工程」與「參訪時不得拍照」，光寫「不得洩漏資訊」不夠。

**為什麼保密合約對你很重要：** 營業秘密要受法律保護，必須是所有人「已採取合理之保密措施」的資訊（營業秘密法 §2，TW-28）。沒簽保密合約就把圖面交出去，往後要主張它是營業秘密就很困難。經濟部智慧財產局的教戰手冊建議與委外廠商簽保密協議、盡量界定保密期間與範圍（公版 TIPO-01），但**智慧財產局沒有公告官方的保密合約範本**，本列立場是依手冊的要點整理的。

**所有列都是 `state: template`。**

---

### NDA-CONF-01 · 保密資訊的範圍
- dimension: 保密（CONF）
- position: 以書面、電子或口頭揭露的技術與商業資訊，包括圖面、規格、BOM、製程參數、樣品、模具、治具，以及參訪廠區時看到的一切；書面資訊標示「機密」，口頭與參訪時揭露者於 [填寫：15] 日內書面確認。
- fallback: 只保護有標示「機密」的資訊，但樣品與參訪時看到的製程一律視為機密。
- walk_away: 只有書面標示的才受保護，參訪與樣品不受保護。
- why: 製造業最容易外流的是在參訪和樣品上，不是在文件上。
- law: TW-28
- state: template · source: manufacturing-tw@0.1.0 · approved_by: — · date: —

### NDA-CONF-02 · 不得還原工程
- dimension: CONF · IP
- position: 收受方不得對樣品、零件、模具進行拆解、量測、分析或還原工程，不得申請以保密資訊為基礎的專利。
- fallback: 為評估是否採購之目的，得進行非破壞性的外觀與功能測試。
- walk_away: 對方要求保留還原工程的權利。
- why: 樣品一旦被拆解量測，你的設計就到了對方手上。
- law: TW-28
- state: template · source: manufacturing-tw@0.1.0 · approved_by: — · date: —

### NDA-CONF-03 · 保密期間
- dimension: CONF · 終止（TERM）
- position: 一般資訊保密 [填寫：5] 年；製程、配方等營業秘密，於其仍屬營業秘密期間持續保密。
- fallback: 一般資訊 3 年；營業秘密 [填寫：10] 年。
- walk_away: 保密期間 1 年以下，且不區分營業秘密。
- why: 智慧財產局的手冊建議盡可能設定特定資訊的保密期間，或約定至該資訊不再具秘密性為止（公版 TIPO-01）。製程的價值通常比一般商業資訊長。
- law: TW-28 · 公版：TIPO-01
- state: template · source: manufacturing-tw@0.1.0 · approved_by: — · date: —

### NDA-CONF-04 · 殘留資訊條款（residuals）
- dimension: CONF
- position: 不接受。
- fallback: 只限一般技能與經驗，明文排除圖面、數值、配方、製程參數。
- walk_away: 收受方人員「記憶中保留」的資訊可以自由使用。
- why: 殘留資訊條款等於讓對方的工程師合法帶走他看過的一切。
- law: TW-28
- state: template · source: manufacturing-tw@0.1.0 · approved_by: — · date: —

### NDA-CONF-05 · 返還與銷毀
- dimension: CONF
- position: 揭露方要求或合約終止時，收受方於 [填寫：10] 個工作日內返還或銷毀全部保密資訊、樣品與複本，並出具書面證明。
- fallback: 依法令須保存的備份可以保留，但仍受保密義務拘束。
- walk_away: 沒有返還義務。
- why: 沒有返還，保密期間屆滿時資料仍在對方手上。
- law: —
- state: template · source: manufacturing-tw@0.1.0 · approved_by: — · date: —

### NDA-REF-01 · 違約金
- dimension: 退款、扣款、違約金（REF）
- position: 違反保密義務時，違約金新台幣 [填寫：____]，不影響揭露方請求其他損害賠償的權利。
- fallback: 違約金作為損害賠償總額預定。
- walk_away: 我方是收受方，而對方要求的違約金高於我方從這次合作能得到的利益的 [填寫：10] 倍。→ R1
- why: 營業秘密的損害很難證明；約定違約金可以省下舉證，但過高時法院可以酌減（民法 §252）。故意侵害時，法院可以判到損害額的三倍（營業秘密法 §13 II）。
- law: TW-309 · TW-28
- state: template · source: manufacturing-tw@0.1.0 · approved_by: — · date: —

### NDA-ETH-01 · 不得招攬
- dimension: 道德與限制（ETH）
- position: 不放在保密合約裡。
- fallback: 雙向、限於直接參與本案的人員、期間 12 個月。
- walk_away: 單向，或禁止僱用對方「任何」員工超過 12 個月。→ R3
- why: 保密合約的目的是保密，不是限制人才流動。
- law: —
- state: template · source: manufacturing-tw@0.1.0 · approved_by: — · date: —

### NDA-LAW-01 · 準據法與管轄
- dimension: 準據法（LAW）
- position: 中華民國法律；以 [填寫：我方所在地] 地方法院為第一審管轄法院。（智慧財產案件，依法可能由智慧財產及商業法院管轄 [待查核]）
- fallback: 對方所在地的台灣法院。
- walk_away: 外國法、外國法院。→ R4
- why: 同 CPO-LAW-01。
- law: TW-338
- state: template · source: manufacturing-tw@0.1.0 · approved_by: — · date: —

---

*本檔由 AI 撰寫，不是法律意見。立場是建議起點，必須由公司有權限的人核准後才算數。*
