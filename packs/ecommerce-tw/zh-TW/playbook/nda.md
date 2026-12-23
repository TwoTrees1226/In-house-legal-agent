---
file: playbook/nda
contract_type: 保密協議（NDA）
posture: both
decision_type: nda.mutual_our_paper / nda.other
pack: ecommerce-tw@0.1.0
language: zh-TW
written_by: Claude (AI)
---

# Playbook：保密協議

電商簽保密協議最常見的場合：和品牌談代理或聯名、和代工廠談新品、和投資人或收購方談營運數據。**最常見的錯不是條款寫不好，而是「這根本不是保密協議」**：如果對方的版本夾帶獨家、授權、不得接觸其他供應商或不得自行開發，它就是有商業條款的合約，要改走其他 decision_type。

**每一列都是 `state: template`。**

---

### NDA-TYPE-01 · 先確認是不是保密協議
- dimension: —
- position: 只有保密義務、例外、期間、返還、準據法。
- fallback: —
- walk_away: 夾帶獨家、授權、禁止招攬、競業、最低採購或合作承諾。→ 改走對應的 decision_type，通常觸發 R2 或 R3
- why: 「只是 NDA」是最常不經審閱就簽的文件。
- law: —
- state: template · source: ecommerce-tw@0.1.0 · approved_by: — · date: —

### NDA-DIR-01 · 單向或雙向
- dimension: CONF
- position: 雙向。
- fallback: 只有我方完全是接收方時，接受單向。
- walk_away: 我方要揭露銷售數據、會員輪廓、供應商價格，卻簽只保護對方的單向保密協議。
- why: 電商最值錢的機密是銷售數據與進貨成本。
- law: EC-46
- state: template · source: ecommerce-tw@0.1.0 · approved_by: — · date: —

### NDA-PD-01 · 個資不進保密協議
- dimension: COMP
- position: 保密協議下不交換可識別個人的會員或訂單資料；需要時改用彙總或去識別化數據。
- fallback: —
- walk_away: 以保密協議為依據交出會員名單。→ R2
- why: 保密協議不是個資法上提供給第三方的合法依據（EC-20）。
- law: EC-20
- state: template · source: ecommerce-tw@0.1.0 · approved_by: — · date: —

### NDA-TERM-01 · 期間
- dimension: TERM
- position: 揭露期 1 年；保密義務至揭露後 3 年；營業秘密在仍符合要件期間持續保密。
- fallback: 保密義務 5 年。
- walk_away: 所有資訊永久保密且沒有例外。
- why: 永久義務無法管理。
- law: EC-46
- state: template · source: ecommerce-tw@0.1.0 · approved_by: — · date: —

### NDA-PEN-01 · 違約金
- dimension: REF
- position: 不約定違約金，請求實際損害並可聲請禁止。
- fallback: 雙方對等的違約金 [填寫：新台幣 ____]。
- walk_away: 只有我方負擔的高額違約金。→ R1
- why: 法院可酌減過高的違約金，但單方高額違約金本身就是不對等的訊號（EC-40）。
- law: EC-40
- state: template · source: ecommerce-tw@0.1.0 · approved_by: — · date: —

### NDA-LAW-01 · 準據法與管轄
- dimension: LAW
- position: 中華民國法律；[填寫：公司所在地] 地方法院。
- fallback: 對方所在地的台灣法院。
- walk_away: 外國法與外國法院。→ R4
- why: 爭議地點決定條款有沒有用。
- law: EC-45
- state: template · source: ecommerce-tw@0.1.0 · approved_by: — · date: —

---

## 可以自己簽的保密協議

同時符合下列條件，就是 `nda.mutual_our_paper`，任一主管可簽：
- 使用公司範本，**一字未改**；
- 雙向；
- 對方是公司，不是個人；
- 沒有附件、沒有合作或開發的描述；
- 不交換個資。

任何一項不符合，送法務窗口。
