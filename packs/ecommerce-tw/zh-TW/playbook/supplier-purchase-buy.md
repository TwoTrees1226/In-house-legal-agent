---
file: playbook/supplier-purchase-buy
contract_type: 進貨、委託代工（OEM/ODM）、寄賣
posture: buy
decision_type: buy.supplier
pack: ecommerce-tw@0.1.0
language: zh-TW
public_model: 無。進出口採購請併用進出口貿易包；代工的智慧財產問題請參考製造業包
written_by: Claude (AI)
---

# Playbook：進貨、代工、寄賣

電商把商品賣給消費者，商品出問題時，消費者找的是我們。消保法對商品責任採無過失責任：製造者負責，經銷商也要連帶負責，**輸入商品的企業視為製造者**（消保法第 7 條至第 9 條，EC-13）。所以進貨合約最重要的不是價格，而是**出事時能不能往回找供應商**。

**每一列都是 `state: template`。**

---

### SUP-COMP-01 · 商品合法性保證
- dimension: COMP
- position: 供應商保證商品符合台灣法規（商品檢驗、標示、成分、許可或登錄），提供檢驗報告與許可文件；法規不符時，由供應商負擔下架、退貨與罰鍰。
- fallback: 至少提供檢驗報告，標示由我方負責。
- walk_away: 管制品類（食品、化粧品、醫療器材、電器）無法提供許可或檢驗文件。→ R5
- why: 被罰、被下架的是上架的我們（EC-33、EC-36）。
- law: EC-33 · EC-36
- state: template · source: ecommerce-tw@0.1.0 · approved_by: — · date: —

### SUP-LIA-01 · 商品責任與保險
- dimension: LIA
- position: 因商品瑕疵造成消費者損害時，由供應商賠償我方並補償我方對消費者的賠償；供應商投保產品責任險並以我方為附加被保險人。
- fallback: 供應商的補償以一年採購額的 [填寫：2] 倍為上限，但人身傷害不設上限。
- walk_away: 供應商對商品責任完全免責。→ R1
- why: 對消費者我們無法免責，只能在進貨合約把風險往回轉。
- law: EC-13
- state: template · source: ecommerce-tw@0.1.0 · approved_by: — · date: —

### SUP-RECALL-01 · 下架與回收
- dimension: FM
- position: 發現安全疑慮時，供應商在 [填寫：48] 小時內配合調查、提供批號資料，並負擔回收費用。
- fallback: —
- walk_away: —
- why: 回收的速度決定事件大小；出事時才談合作就太晚了。發生時同時觸發 E7。
- law: EC-13
- state: template · source: ecommerce-tw@0.1.0 · approved_by: — · date: —

### SUP-QA-01 · 驗收與瑕疵通知
- dimension: SLA
- position: 我方收貨後 [填寫：14] 日內抽驗；隱藏瑕疵於發現後通知即可主張；不良率超過 [填寫：2]% 可整批退貨。
- fallback: 收貨 7 日內通知明顯瑕疵。
- walk_away: 「收貨即視為驗收合格」且沒有隱藏瑕疵的例外。
- why: 買賣有檢查通知義務，未及時通知可能視為承認（民法第 356 條，EC-42）；所以期間要寫得可行。
- law: EC-42
- state: template · source: ecommerce-tw@0.1.0 · approved_by: — · date: —

### SUP-IP-01 · 智慧財產與仿冒
- dimension: IP
- position: 供應商保證商品不侵害他人商標、專利、著作權，並負擔侵權爭議的費用與損失。
- fallback: —
- walk_away: 對來源不明、仿冒疑慮高的商品無法提供授權或來源證明。
- why: 平台收到侵權檢舉會直接下架（`marketplace-seller.md` MKT-IP-01）。
- law: —
- state: template · source: ecommerce-tw@0.1.0 · approved_by: — · date: —

### SUP-OEM-01 · 代工：設計、模具、配方歸屬
- dimension: IP
- position: 我方提供或付費開發的設計、模具、配方、包材歸我方所有；代工廠不得為他人生產相同或近似商品；合約結束時模具與文件交還。
- fallback: 模具歸代工廠，但我方有權以殘值買回並移至其他工廠。
- walk_away: 設計與配方歸代工廠，或我方不能換廠。→ R2
- why: 換不了廠，品牌就被代工廠綁住。
- law: EC-43
- state: template · source: ecommerce-tw@0.1.0 · approved_by: — · date: —

### SUP-MOQ-01 · 最低訂購量與獨家
- dimension: TERM
- position: 最低訂購量以單次訂單計，不設年度保底；不給供應商獨家供貨權。
- fallback: 年度保底不超過 [填寫：新台幣 ____]，並可延到下一年度。
- walk_away: 超過 R3 門檻的年度保底，或承諾不得向其他供應商採購。→ R3
- why: 電商的銷量波動大，保底量一旦賣不掉就是庫存。
- law: —
- state: template · source: ecommerce-tw@0.1.0 · approved_by: — · date: —

### SUP-DEL-01 · 交期與遲延
- dimension: SLA
- position: 遲延交貨每日按該批貨款 [填寫：0.1]% 計違約金，上限 [填寫：10]%；遲延超過 [填寫：30] 天我方可解除該批訂單。
- fallback: 只有解除權，沒有違約金。
- walk_away: —
- why: 我們對消費者寫了出貨時間（CON-DEL-01），供應商遲延就是我們違約。
- law: EC-40
- state: template · source: ecommerce-tw@0.1.0 · approved_by: — · date: —

### SUP-CONS-01 · 寄賣
- dimension: PAY
- position: 寄賣商品所有權屬於供應商；我方只就保管中的故意或重大過失負責；未售出商品在合約結束後 [填寫：30] 日內退回或由供應商取回。
- fallback: —
- walk_away: 寄賣商品的遺失、過期一律由我方負擔。
- why: 寄賣看起來沒有進貨成本，但保管風險和過期商品會留在我們手上。
- law: —
- state: template · source: ecommerce-tw@0.1.0 · approved_by: — · date: —

### SUP-LAW-01 · 準據法與管轄
- dimension: LAW
- position: 中華民國法律；台灣法院。
- fallback: 國外供應商要求其本國法時，改約定在台灣仲裁。
- walk_away: 外國法、外國法院，且我方在當地沒有任何據點。→ R4
- why: 國外供應商請併用進出口貿易包的貿易條件與付款立場。
- law: EC-45
- state: template · source: ecommerce-tw@0.1.0 · approved_by: — · date: —
