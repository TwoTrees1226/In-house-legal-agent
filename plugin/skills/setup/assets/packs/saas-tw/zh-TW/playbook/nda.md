---
file: playbook/nda
contract_type: 保密協議（NDA）
posture: both
decision_type: nda.mutual_our_paper / nda.other
pack: saas-tw@0.1.0
---

# Playbook：保密協議（NDA）

**最常見的錯誤不是條款寫得不好，而是「這不是 NDA」。** 對方的 NDA 裡若夾帶獨家、智財授權、禁止招攬、禁止與競爭者往來、或一段「雙方同意合作開發」，它就不是 NDA，是一份有商業條款的合約，要用別的 decision_type 送審（見 `triage` 第一步）。

**所有列都是 `state: template`。**

---

### NDA-TYPE-01 · 先確認它是 NDA
- dimension: —
- position: 只含保密義務、例外、期間、返還、準據法。
- fallback: —
- walk_away: 夾帶獨家、授權、禁止招攬、競業、最低採購或合作承諾。→ 改走對應 decision_type，多半觸發 R2 或 R3
- why: 「只是 NDA」是最常被不經審閱就簽掉的文件名稱。
- law: —
- state: template · source: saas-tw@0.1.0 · approved_by: — · date: —

### NDA-DIR-01 · 單向或雙向
- dimension: CONF
- position: 雙向。
- fallback: 單向但只在**我方純粹是接收方**時（例如對方給我們看需求文件，我們不會揭露任何東西）。
- walk_away: 我方要揭露產品或技術資料，卻簽了只保護對方的單向 NDA。
- why: 業務在 demo 時常會展示路線圖與架構，單向 NDA 等於把這些給出去。
- law: TW-28
- state: template · source: saas-tw@0.1.0 · approved_by: — · date: —

### NDA-DEF-01 · 機密資訊定義與例外
- dimension: CONF
- position: 標示為機密，或依性質一般人可合理理解為機密之資訊；例外包含已公開、已合法持有、獨立開發、自第三人合法取得、依法令要求揭露（須通知對方）。
- fallback: 只保護有標示者，但口頭揭露在 [填寫：30] 日內書面確認。
- walk_away: 沒有任何例外，或「獨立開發」被刪除。
- why: 沒有「獨立開發」例外，我方自己做出來的功能都可能被指控使用對方機密。
- law: TW-28
- state: template · source: saas-tw@0.1.0 · approved_by: — · date: —

### NDA-TERM-01 · 期間
- dimension: TERM
- position: 揭露期間 1 年；保密義務至揭露後 3 年；營業秘密在仍符合要件期間持續保密。
- fallback: 保密義務 5 年。
- walk_away: 一切資訊永久保密，且無例外。
- why: 永久義務管理不了，也讓所有員工永遠在違約邊緣。
- law: TW-28
- state: template · source: saas-tw@0.1.0 · approved_by: — · date: —

### NDA-RES-01 · 殘留資訊（residuals）
- dimension: IP
- position: 我方是**揭露方**時，刪除殘留資訊條款；我方是接收方時，可以接受。
- fallback: 殘留資訊不包含原始碼、專利資訊與個人資料。
- walk_away: 對方要求寬鬆的殘留資訊條款，而我方要揭露技術架構或原始碼。→ R2
- why: 寬鬆的殘留資訊條款實質上是一個免費授權。
- law: —
- state: template · source: saas-tw@0.1.0 · approved_by: — · date: —

### NDA-PEN-01 · 違約金
- dimension: REF
- position: 不約定違約金，依實際損害請求並得聲請禁止。
- fallback: 違約金 [填寫：新臺幣 ____ 元]，且雙方對等。
- walk_away: 只有我方負擔的高額違約金。→ R1
- why: 違約金過高法院可酌減（TW-04），但單方高額違約金在談判上就是不對等的訊號。
- law: TW-04
- state: template · source: saas-tw@0.1.0 · approved_by: — · date: —

### NDA-RET-01 · 返還與銷毀
- dimension: TERM
- position: 經請求時返還或銷毀；依法令或內部備份機制保存者，繼續負保密義務。
- fallback: 出具銷毀確認書。
- walk_away: 須從所有備份中立即刪除。
- why: 做不到的承諾，就是確定的違約。
- law: —
- state: template · source: saas-tw@0.1.0 · approved_by: — · date: —

### NDA-LAW-01 · 準據法與管轄
- dimension: LAW
- position: 中華民國法律，臺灣臺北地方法院。
- fallback: 對方所在地的台灣法院。
- walk_away: 外國法與外國法院。→ R4
- why: 同 `SUB-LAW-01`。
- law: TW-21 · TW-22
- state: template · source: saas-tw@0.1.0 · approved_by: — · date: —

---

## 最低標準：可以自己簽的 NDA

符合以下全部，屬 `nda.mutual_our_paper`，任一主管可簽：
- 使用公司 NDA 範本，**一字未改**；
- 雙向；
- 對方是公司，不是個人；
- 沒有附件、沒有合作或開發的描述。

任何一項不符，送法務窗口。
