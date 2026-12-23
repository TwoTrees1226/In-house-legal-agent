---
file: playbook/outsourced-processing-buy
contract_type: 委外加工、外包製程
posture: buy
decision_type: buy.outsourced_processing
pack: manufacturing-tw@0.1.0
language: zh-TW
written_by: Claude（AI）
---

# Playbook：委外加工（買方，定作人）

**什麼時候用：** 你把一道製程（電鍍、熱處理、塗裝、射出、CNC、組裝）交給外面的加工廠，通常還把自己的料、模具、治具一起交出去。

**第一件事，這是承攬。** 加工廠為你完成一定的工作、你付報酬，這是民法 §490 的承攬（TW-320）。所以：瑕疵修補、減少報酬、發見期間都依承攬的規定；而且**紙本的承攬契據要貼印花稅，按金額千分之一**，印花稅法明列「代理加工契據」屬於承攬契據（TW-20）。

**第二件事，加工廠是你的履行輔助人。** 它延誤或做壞，對你的客戶來說就是你延誤或做壞（民法 §224，TW-314）。所以這份合約的條件，要盡量和 `customer-po-sell.md` 對齊。

**所有列都是 `state: template`。**

---

### OUT-SLA-01 · 交期與延誤
- dimension: 服務交付（SLA，交期）
- position: 交期為確定期限；逾期違約金每日為該批加工費的千分之 [填寫：3]，上限為該批加工費的 [填寫：20]%；因延誤致我方被客戶扣款者，加工廠另補償實際被扣金額，以 [填寫：該批加工費的 3 倍] 為上限。
- fallback: 只約定違約金，上限 20%。
- walk_away: 加工廠不負遲延責任。→ 落差表；考慮第二家加工廠
- why: 加工費通常只占產品價值的一小部分，但延誤的損失用的是整個產品的價值計算。補償條款讓兩者稍微對得上。
- law: TW-321（民法 §502 承攬遲延）· TW-309
- state: template · source: manufacturing-tw@0.1.0 · approved_by: — · date: —

### OUT-IP-01 · 我方交付的料件、模具與治具
- dimension: 智財（IP）· 付款（PAY）
- position: 我方交付的原料、半成品、模具、治具，所有權始終歸我方；加工廠以善良管理人注意義務保管，標示為我方所有，不得用於他人產品、不得設定擔保、不得留置；合約終止或我方要求時 [填寫：5] 個工作日內返還。
- fallback: 加工費有爭議時，加工廠可以留置與該爭議批次直接有關的料件，但不得留置模具。
- walk_away: 加工廠可以就任何未付款項留置我方全部料件與模具。
- why: 加工廠占有你的料與模具，而且債權與這些物有牽連關係，依民法 §928 可能主張留置權（TW-325）。一套模具被扣住，整條產線就停了；合約要先處理。
- law: TW-325
- state: template · source: manufacturing-tw@0.1.0 · approved_by: — · date: —

### OUT-REF-01 · 損耗率與盤點
- dimension: 退款、扣款（REF）
- position: 約定合理損耗率 [填寫：2]%；超過部分由加工廠以我方成本賠償。每 [填寫：季] 對帳盤點一次。
- fallback: 損耗率 3%，每半年盤點。
- walk_away: 沒有損耗率、沒有盤點權。
- why: 料在別人手上，沒有約定損耗率和盤點，就不知道料到底去了哪裡。
- law: —
- state: template · source: manufacturing-tw@0.1.0 · approved_by: — · date: —

### OUT-SLA-02 · 品質與瑕疵
- dimension: SLA（品質）
- position: 加工品質依我方規格書與檢驗標準；有瑕疵時，加工廠於 [填寫：3] 個工作日內免費重工或補作，並負擔我方因此增加的檢驗與運費。瑕疵於交付後 [填寫：12] 個月內發見者，我方均得主張。
- fallback: 重工期限 5 個工作日；發見期間依民法 §498 的一年。
- walk_away: 加工廠不負瑕疵責任，或只退還該批加工費。
- why: 沒有約定時，定作人可以定相當期限請求修補，逾期可以自行修補並請求費用，也可以解約或減少報酬；可歸責於承攬人時另可請求損害賠償（民法 §493–§495）。瑕疵自交付後經過一年才發見的，不得主張（民法 §498）。要配合你對客戶的保固期。
- law: TW-320 · TW-321
- state: template · source: manufacturing-tw@0.1.0 · approved_by: — · date: —

### OUT-ASGN-01 · 再轉包
- dimension: 轉讓與再委託（ASGN）
- position: 加工廠非經我方書面同意，不得再轉包。
- fallback: 可以轉包特定製程，但須事先告知轉包廠名稱，並對轉包廠的行為負同一責任。
- walk_away: 可以自由轉包、不必告知。
- why: 你的客戶可能要求追溯每一道製程（QA-CHG-01）；不知道是誰在做，就沒辦法回答，也沒辦法管保密。
- law: TW-314
- state: template · source: manufacturing-tw@0.1.0 · approved_by: — · date: —

### OUT-CONF-01 · 圖面與製程保密
- dimension: 保密（CONF）
- position: 我方提供的圖面、製程參數、樣品，只能用於本合約；不得還原工程；合約終止時返還或銷毀並出具證明。違反時違約金 [填寫：新台幣 ____]，不影響其他損害賠償。
- fallback: 違約金改為損害賠償總額預定。
- walk_away: 沒有保密條款。
- why: 要主張營業秘密，必須證明你已經採取合理保密措施（營業秘密法 §2）。把圖面交給加工廠卻沒有保密約定，往後就很難主張那是營業秘密。智慧財產局的中小企業營業秘密檢核表也把委外廠商的保密列為檢核項目（公版 TIPO-02）。
- law: TW-28 · 公版：TIPO-01、TIPO-02
- state: template · source: manufacturing-tw@0.1.0 · approved_by: — · date: —

### OUT-EMP-01 · 加工廠的人在我方廠區作業時
- dimension: 雇主責任轉嫁（EMP）
- position: 加工廠的人員原則上在其自己廠區作業。必須進入我方廠區時，改依 `equipment-buy.md` 的 EQP-EMP-01 處理（風險評估、告知、協議組織）。
- fallback: —
- walk_away: 加工廠派人長期在我方產線上、聽我方班長指揮、打我方的卡。
- why: 這種安排在法律上可能被認定是勞動關係而非承攬（勞動部「勞動契約認定指導原則」，公版 MOL-01）；同時，原事業單位就職業災害補償與承攬人負連帶責任（職安法 §25、勞基法 §62、§63）。
- law: TW-331 · TW-332 · TW-12
- state: template · source: manufacturing-tw@0.1.0 · approved_by: — · date: —

### OUT-TERM-01 · 我方中途終止
- dimension: 終止（TERM）
- position: 我方得隨時以書面終止未完成的加工，僅支付已完成部分的加工費。
- fallback: 另賠償加工廠已投入的專用材料成本。
- walk_away: 終止時須支付全部加工費。
- why: 承攬的定作人在工作完成前得隨時終止，但應賠償承攬人因此所受的損害（民法 §511）。約定賠償範圍，比事後爭執好。
- law: TW-321
- state: template · source: manufacturing-tw@0.1.0 · approved_by: — · date: —

### OUT-PAY-01 · 付款與印花稅
- dimension: 付款、稅（PAY）
- position: 每批加工品經我方檢驗合格後月結 [填寫：60] 日。紙本合約由立約人各自依印花稅法貼用印花稅票。
- fallback: 月結 30 日。
- walk_away: 交貨前預付全部加工費。
- why: 報酬原則上於工作交付時給付（民法 §505），以檢驗合格為付款條件要寫清楚。承攬契據按金額千分之一貼印花，對長期加工合約不是小數字，最好在用紙本或電子方式簽署前，先請會計師確認。
- law: TW-321 · TW-20
- state: template · source: manufacturing-tw@0.1.0 · approved_by: — · date: —

---

*本檔由 AI 撰寫，不是法律意見。立場是建議起點，必須由公司有權限的人核准後才算數。*
