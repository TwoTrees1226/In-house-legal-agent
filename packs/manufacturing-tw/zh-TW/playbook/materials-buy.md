---
file: playbook/materials-buy
contract_type: 原物料與零組件採購
posture: buy
decision_type: buy.materials.po / buy.materials.framework
pack: manufacturing-tw@0.1.0
language: zh-TW
written_by: Claude（AI）
---

# Playbook：原物料與零組件採購（買方）

**什麼時候用：** 你向供應商買原物料、零組件、包材。單次採購用我方採購單（`buy.materials.po`）；年度合約、最低採購量、或必須用供應商條款時，走 `buy.materials.framework`。

**第一件事：這份合約的條件要對齊你賣給客戶的條件。** 你在 `customer-po-sell.md` 接受的交期、品質、索賠期間，有多少能轉嫁到這裡？見 `policies/delay-cascade.md` 的落差表。

**另一件事：** 大型原料廠（鋼廠、石化、晶片代理商）的條款通常談不動。談不動的時候，目標不是改條款，而是**知道落差在哪裡**，再用營運手段（雙來源、安全庫存、報價）補。

**所有列都是 `state: template`。**

---

### MAT-TYPE-01 · 我方採購單條款
- dimension: 變更控制（CHG）
- position: 採購單背面印我方採購條件，並寫明「供應商之報價單、訂單確認書與本條件不一致之條款，非經本公司書面同意不生效力」；供應商以出貨或確認書接受。
- fallback: 年度合約優先，採購單只記載數量、價格、交期。
- walk_away: 供應商的銷售條件完全優先，且排除交期承諾與瑕疵擔保。→ 依 R4 校正或接受紀錄
- why: 條款之爭（民法 §160 II）在買方這一邊也一樣：誰的版本最後被「照做」，誰就贏。
- law: TW-302 · TW-303
- state: template · source: manufacturing-tw@0.1.0 · approved_by: — · date: —

### MAT-SLA-01 · 交期確認
- dimension: 服務交付（SLA，交期）
- position: 供應商於收到採購單 [填寫：2] 個工作日內書面確認交期；確認後的交期是確定期限。
- fallback: 確認交期為「預定」，但延誤超過 [填寫：5] 個工作日時，我方得取消該批且不負費用。
- walk_away: 交期「僅供參考」、沒有確認義務，而且這是 S1 落差表上的關鍵料件。→ 寫進落差表，由總經理決定承擔或改來源
- why: 這是 `delay-cascade.md` 工具 1 的 A 數字。沒有書面確認，你回覆給客戶的交期就沒有根據。
- law: TW-311
- state: template · source: manufacturing-tw@0.1.0 · approved_by: — · date: —

### MAT-REF-01 · 延誤的責任
- dimension: 退款、扣款、違約金（REF）
- position: 逾期違約金每日為延誤料件金額的千分之 [填寫：2]，上限 [填寫：10]%；**另外**，因供應商延誤致我方被客戶扣款或負擔停線費者，供應商應補償我方實際被扣金額，以 [填寫：該批料件金額的 3 倍] 為上限。
- fallback: 只約定違約金；或只約定補償我方被扣款的金額，上限為該批料件金額。
- walk_away: 對關鍵料件，供應商不負任何遲延責任，也沒有延誤通知義務。→ 落差表
- why: 對齊下游。下游罰你的，上游要能分擔一部分；這是工具 3 的右欄。
- law: TW-309 · TW-312 · TW-315
- state: template · source: manufacturing-tw@0.1.0 · approved_by: — · date: —

### MAT-FM-01 · 延誤通知與配貨
- dimension: 不可抗力（FM）
- position: 供應商知道可能延誤或配貨時，[填寫：2] 個工作日內書面通知原因、影響數量與新交期；未通知者不得主張不可抗力。配貨時，我方的分配比例不得低於過去 [填寫：6] 個月的平均採購比例。
- fallback: 5 個工作日內通知；配貨時「公平分配」。
- walk_away: 不可抗力包括「原料短缺」「供應商的供應商延誤」，而且沒有通知義務。
- why: 上游的通知期必須短於你對下游的通知期，中間的天數是你換供應商或調整排程的時間（工具 4）。
- law: TW-311
- state: template · source: manufacturing-tw@0.1.0 · approved_by: — · date: —

### MAT-SLA-02 · 進料檢驗期間與隱藏瑕疵
- dimension: SLA（品質）
- position: 我方於收貨後 [填寫：30] 日內完成進料檢驗；依通常檢查不能發見的瑕疵，於發見後 [填寫：10] 個工作日內通知即可，期間以交貨後 [填寫：24] 個月為限。
- fallback: 檢驗期 15 日；隱藏瑕疵期間 12 個月。
- walk_away: 供應商要求收貨即視為驗收，排除隱藏瑕疵的責任。
- why: 民法 §356 要求「從速檢查」。你的檢驗期要配合你對客戶的保固期：客戶可以在 12 個月後向你索賠，你卻只能在收貨 7 天內向供應商主張，中間的落差就是你的。
- law: TW-318 · TW-319
- state: template · source: manufacturing-tw@0.1.0 · approved_by: — · date: —

### MAT-CHG-01 · 供應商的變更通知（PCN）
- dimension: 變更控制（CHG）
- position: 供應商變更原料、配方、製程、生產地點前 [填寫：90] 日書面通知，經我方書面同意才能出貨變更後的料件。
- fallback: 60 日前通知；重大變更須同意，其他變更通知即可。
- walk_away: 供應商可以不通知變更。
- why: 你對客戶有 QA-CHG-01 的變更通知義務。上游偷偷換料，你對客戶就是違約。
- law: —
- state: template · source: manufacturing-tw@0.1.0 · approved_by: — · date: —

### MAT-COMP-01 · 合規文件
- dimension: 合規（COMP）
- position: 供應商隨貨或每年提供 RoHS、REACH、衝突礦產、材質證明（CoA）等文件，並擔保內容真實；文件不實致我方受罰或被客戶索賠者，供應商負責。
- fallback: 提供文件，但只擔保「據其所知」。
- walk_away: 不提供任何合規文件。→ 你對客戶的 QA-COMP-01 就沒有根據
- why: 你對下游的每一份聲明，都要有上游的文件撐著。
- law: —
- state: template · source: manufacturing-tw@0.1.0 · approved_by: — · date: —

### MAT-TERM-01 · 最低採購量與取消
- dimension: 終止（TERM）
- position: 不承諾最低採購量；已下的採購單在交期 [填寫：30] 日前可以取消或延後，不負費用。
- fallback: 承諾年度採購量的 [填寫：70]%，但客戶取消訂單時同比例減少；NCNR 料件事先標明。
- walk_away: 最低採購量超過 12 個月或高於 [填寫：金額]，而且客戶那一端沒有對應的預測量責任。→ R3、S1
- why: 你對上游的承諾，要對應到客戶對你的承諾（工具 5）。沒有對應，就是你一個人在賭客戶的需求。
- law: —
- state: template · source: manufacturing-tw@0.1.0 · approved_by: — · date: —

### MAT-PRICE-01 · 價格有效期
- dimension: 調價（PRICE）
- position: 單價於 [填寫：6] 個月內固定；之後依雙方同意的指數調整，只調整超過 [填寫：5]% 的部分。
- fallback: 每季議價；漲價須 30 日前通知，通知前的採購單仍依原價。
- walk_away: 供應商可以隨時漲價，已確認的採購單也適用。
- why: 和你對客戶的 CPO-PRICE-01 用同一個指數、同一個門檻，原物料漲價才能兩邊一起調。
- law: TW-27 · 公版：PCC-01
- state: template · source: manufacturing-tw@0.1.0 · approved_by: — · date: —

### MAT-PAY-01 · 保留所有權
- dimension: 付款（PAY）
- position: 不接受供應商保留所有權至貨款付清。
- fallback: 接受，但僅限於尚未投入生產的原料，且不影響我方正常加工與出售。
- walk_away: 保留所有權及於加工後的成品，且已依動產擔保交易法登記。
- why: 附條件買賣經登記後可以對抗善意第三人（動產擔保交易法 §5、§26）。你的成品被供應商主張所有權，會卡住你對客戶的交貨。
- law: TW-326
- state: template · source: manufacturing-tw@0.1.0 · approved_by: — · date: —

---

*本檔由 AI 撰寫，不是法律意見。立場是建議起點，必須由公司有權限的人核准後才算數。*
