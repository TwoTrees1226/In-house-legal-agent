---
file: playbook/oem-quality-buy
contract_type: OEM／ODM 代工、品質協議、模具
posture: buy
decision_type: buy.oem_quality
pack: trade-tw@0.1.0
language: zh-TW
---

# Playbook：代工、品質協議與模具（買方）

貿易商找工廠代工，最常吃的虧有三種：**樣品很好、大貨不一樣；模具是我們付錢、工廠說是它的；做起來之後，工廠直接賣給我們的客戶。** 這份 playbook 對應這三件事。

**所有列都是 `state: template`。**

---

### OEM-SPEC-01 · 規格與簽認樣品
- dimension: SLA
- position: 規格書、圖面與雙方簽名的「簽認樣品」（golden sample）一式三份，雙方與檢驗機構各存一份；規格與樣品衝突時，以 [填寫：規格書] 為準。
- fallback: 只有簽認樣品，沒有書面規格時，以照片與量測紀錄補足。
- walk_away: 只有電子郵件裡的照片，沒有任何簽認。
- mirror: EXP-WAR-01
- why: 品質爭議的第一個問題永遠是「符合什麼」。沒有簽認樣品，就沒有標準。
- law: TW-101 · TW-05
- state: template · source: trade-tw@0.1.0 · approved_by: — · date: —

### OEM-AQL-01 · 出貨前檢驗與驗收
- dimension: SLA
- position: 出貨前由我方或我方指定的第三方檢驗機構依 [填寫：AQL 標準與等級] 抽驗；**出貨前檢驗合格不等於最終驗收**，到貨後我方仍保有 IMP-INSP-01 的檢驗與通知權利。
- fallback: 出貨前檢驗合格視為數量與外觀的驗收，但隱藏瑕疵不在此限。
- walk_away: 出貨前檢驗合格即為最終驗收，我方喪失所有瑕疵請求權。
- mirror: IMP-INSP-01
- why: 抽驗只能看見抽到的東西。把它當成最終驗收，等於放棄對隱藏瑕疵的保障。
- law: TW-101 · TW-102
- state: template · source: trade-tw@0.1.0 · approved_by: — · date: —

### OEM-CHG-01 · 變更通知
- dimension: CHG
- position: 工廠變更原料、零件供應商、製程、生產地點，至少 [填寫：60] 日前書面通知並取得我方書面同意；未經同意變更造成的損失，由工廠負擔。
- fallback: 只有影響規格或法規認證的變更需要同意，其他變更只需通知。
- walk_away: 工廠可以自行變更任何東西。
- mirror: —
- why: 大貨與樣品不一樣，最常見的原因是工廠換了料。換料也可能讓我們已取得的檢驗或認證失效。
- law: —
- state: template · source: trade-tw@0.1.0 · approved_by: — · date: —

### OEM-TOOL-01 · 模具與治具的所有權
- dimension: IP
- position: 我方付費或分攤的模具、治具，所有權屬我方；工廠只能用於生產我方訂單；工廠應保險、維護並標示「某公司所有」；我方要求時，於 [填寫：14] 日內交還。
- fallback: 分期攤提的模具，攤提完成後所有權移轉給我方；攤提期間工廠仍不得用於他人訂單。
- walk_away: 我方付了模具費，所有權卻屬工廠，或沒有寫。→ R2
- mirror: —
- why: 模具是換工廠時最大的障礙。沒有書面約定，「模具費」很容易被解讀成一次性的開發費用，而不是買模具。
- law: TW-109
- state: template · source: trade-tw@0.1.0 · approved_by: — · date: —

### OEM-IP-01 · 設計、改良與品牌
- dimension: IP
- position: 我方提供的設計、圖面、規格、品牌，以及工廠依此所做的改良，權利屬我方；工廠不得申請相關專利或商標。
- fallback: 工廠自己既有的技術仍屬工廠，但授權我方為本產品免費使用。
- walk_away: ODM 產品，工廠保留所有設計權利，且可以把同一設計賣給任何人，而我方要在當地以自有品牌獨家銷售。
- mirror: DSA-TM-01
- why: ODM 的設計本來就屬工廠，這不是錯；錯的是我們以為自己買到了獨家。
- law: TW-108 · TW-109
- state: template · source: trade-tw@0.1.0 · approved_by: — · date: —

### OEM-NC-01 · 不為他人生產、不直接接觸我方客戶
- dimension: CONF
- position: 工廠不得使用我方的模具、設計、品牌為他人生產；在合約期間及結束後 [填寫：24] 個月內，不得直接或間接銷售同一產品給我方介紹或我方出貨的客戶。
- fallback: 只限制使用我方的模具、設計與品牌；客戶部分以 `nda-noncircumvention.md` 的不繞道條款處理。
- walk_away: —
- mirror: NDA-NC-01
- why: 貿易商的價值在於關係。工廠拿到出貨地址就能直接聯絡買方。
- law: TW-28
- state: template · source: trade-tw@0.1.0 · approved_by: — · date: —

### OEM-RECALL-01 · 召回與品質事故的費用分擔
- dimension: LIA
- position: 因工廠責任造成的召回、更換、通知、運費、檢驗與賠償費用，由工廠負擔；我方決定是否召回。
- fallback: 費用以工廠的產品責任保險保額為上限。
- walk_away: 工廠不負擔任何召回費用。
- mirror: IMP-PL-01
- why: 對台灣市場，召回義務在我方（消保法 §10）。
- law: TW-106
- state: template · source: trade-tw@0.1.0 · approved_by: — · date: —

### OEM-AUD-01 · 驗廠與社會責任
- dimension: ETH
- position: 我方或我方指定的第三方，在事先通知後可以驗廠；工廠遵守當地勞動、環保、反賄賂法令，不使用強迫勞動或童工。
- fallback: 每年最多一次，費用由我方負擔。
- walk_away: —
- mirror: —
- why: 歐美買方越來越常要求供應鏈的強迫勞動與環保證明。我們答應買方的，要能向下取得。
- law: —
- state: template · source: trade-tw@0.1.0 · approved_by: — · date: —

### OEM-EOL-01 · 停產與最後採購
- dimension: TERM
- position: 工廠停產前至少 [填寫：6] 個月通知，並給我方最後一次採購的機會；終止後 [填寫：12] 個月內繼續提供維修零件。
- fallback: 停產前 3 個月通知。
- walk_away: 工廠可以隨時停產，而我方對下游有長期供貨承諾。
- mirror: DSA-TERM-01
- why: 我們對經銷商或客戶的供貨承諾，要有上游支撐。
- law: —
- state: template · source: trade-tw@0.1.0 · approved_by: — · date: —

---

*本檔由 AI 撰寫，不構成法律意見。*
