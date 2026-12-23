---
file: playbook/equipment-buy
contract_type: 設備買賣、安裝、試車、維修保養
posture: buy
decision_type: buy.equipment / buy.onsite_work
pack: manufacturing-tw@0.1.0
language: zh-TW
written_by: Claude（AI）
---

# Playbook：設備買賣、安裝與維修（買方）

**什麼時候用：** 買機台、產線、模具、自動化設備，含安裝試車；或委託廠商來廠內做維修保養、施工。

**第一件事，這通常是兩份合約包在一起。** 「買機台」是買賣，「安裝、試車、調機」是承攬。兩者的瑕疵擔保規則不同，印花稅也不同：買賣動產契據每件定額，承攬契據按金額千分之一。財政部的節稅手冊就舉例說，把「買賣加安裝」拆成買賣和安裝兩份合約，可以少繳印花稅（公版 MOF-01）。

**第二件事，廠商的人在你的廠區作業。** 這時你是職業安全衛生法上的「原事業單位」，要事前做風險評估並告知承攬人，共同作業時還要設協議組織（職安法 §26、§27，2025 年修正、2026 年 7 月 1 日施行，TW-331）。這不是合約可以推給廠商的事。

**所有列都是 `state: template`。**

---

### EQP-SLA-01 · 規格與性能保證
- dimension: 服務交付（SLA）
- position: 規格書列明產能（UPH）、良率、稼動率、精度等可量測的性能指標，作為驗收標準；未達成時，廠商於 [填寫：30] 日內改善，仍未達成者我方得退貨解約，或依差距比例減價。
- fallback: 性能指標未達成但差距在 [填寫：10]% 內時，減價 [填寫：比例]，不得解約。
- walk_away: 只有「依廠商標準規格」，沒有任何可量測的性能指標。
- why: 買機台買的是產能。沒有寫進合約的性能，出問題時只能吵「通常效用」（民法 §354）。
- law: TW-318 · TW-319
- state: template · source: manufacturing-tw@0.1.0 · approved_by: — · date: —

### EQP-PAY-01 · 付款里程碑與保留款
- dimension: 付款（PAY）
- position: 訂金 [填寫：30]%、出廠驗收（FAT）後 [填寫：30]%、到廠驗收（SAT）後 [填寫：30]%、保固期滿或 SAT 後 [填寫：12] 個月付最後 [填寫：10]%（保留款）。
- fallback: 保留款 5%，或以廠商開立的銀行保證取代。
- walk_away: 出貨前付清全部款項。
- why: 工程會的財物採購契約範本也把保固保證金放在付清尾款之前、保固期滿才退還（公版 PCC-01）。保留款是你在保固期間唯一的籌碼。
- law: 公版：PCC-01
- state: template · source: manufacturing-tw@0.1.0 · approved_by: — · date: —

### EQP-SLA-02 · 驗收期限
- dimension: SLA · 變更控制（CHG）
- position: 廠商通知安裝完成後 [填寫：30] 日內進行 SAT；SAT 以 [填寫：連續 72 小時] 試車達成性能指標為合格。我方遲延辦理驗收的天數，不計入廠商的遲延。
- fallback: SAT 期限 45 日。
- walk_away: 設備到廠即視為驗收，或開始使用即視為驗收。
- why: 政府採購的驗收期限也是 30 日（無初驗時，政府採購法施行細則 §94），並且機關自己延誤驗收的天數不算廠商遲延（公版 PCC-01）。雙方都有期限，才公平。
- law: 公版：PCC-01、PCC-02
- state: template · source: manufacturing-tw@0.1.0 · approved_by: — · date: —

### EQP-REF-01 · 交機延誤
- dimension: 退款、扣款、違約金（REF）
- position: 逾期違約金每日為合約總價的千分之 1，上限 [填寫：20]%。
- fallback: 上限 10%。
- walk_away: 交機日期「僅供參考」，沒有任何遲延責任。
- why: 這是工程會範本的預設數字（公版 PCC-01、PCC-02）。新產線晚到，客戶的交期就要往後延，見 `delay-cascade.md`。
- law: TW-309 · 公版：PCC-01、PCC-02
- state: template · source: manufacturing-tw@0.1.0 · approved_by: — · date: —

### EQP-LIA-01 · 保固與備品
- dimension: 責任與補償（LIA）
- position: 保固自 SAT 合格日起 [填寫：12] 個月；保固期間 [填寫：48] 小時內到廠；備品與維修服務自交機起至少供應 [填寫：7] 年。
- fallback: 保固 12 個月，到廠時間 72 小時；備品供應 5 年。
- walk_away: 保固自出貨日起算、沒有到廠時間，且不承諾備品供應。
- why: 設備用十年，零件停產第五年你就只能整台換。
- law: TW-319
- state: template · source: manufacturing-tw@0.1.0 · approved_by: — · date: —

### EQP-IP-01 · 控制軟體與遠端連線
- dimension: 智財（IP）· 合規（COMP）
- position: 設備內建軟體的使用授權為永久、隨設備移轉、不另收年費；廠商遠端連線須經我方逐次同意、限於維修目的，連線紀錄由我方保存。
- fallback: 軟體年費自第 [填寫：3] 年起收，金額事先約定。
- walk_away: 軟體授權每年續約、廠商可以遠端鎖機，或廠商可隨時遠端連線、取得生產資料。
- why: 設備的控制軟體被鎖住，等於設備被鎖住；遠端連線則可能是製程參數外流的管道。
- law: TW-28
- state: template · source: manufacturing-tw@0.1.0 · approved_by: — · date: —

### EQP-EMP-01 · 廠內作業的安全衛生
- dimension: 雇主責任轉嫁（EMP）
- position: 進場前，我方完成風險評估並以書面告知廠商工作環境、危害因素與應採取的措施；廠商簽收後依評估結果執行。與我方人員共同作業時，召開協議組織會議、指定工作場所負責人、管制機具與人員進場。廠商負責其人員的安全衛生訓練與保險，並對其再承攬人負責。高風險作業（動火、高架、局限空間、電氣、吊掛）須事先申請許可。
- fallback: —（這一列的內容是法定義務，沒有退讓空間）
- walk_away: 廠商拒絕簽收危害告知、拒絕參加協議組織，或要求我方「全權負責」其人員安全。→ S2
- why: 原事業單位交付承攬時，應事前實施風險評估並告知承攬人，並於承攬期間使承攬人依評估結果確實執行；共同作業時要設協議組織並管制進場（職安法 §26、§27）。原事業單位就職業災害補償與承攬人連帶負責，違反規定致承攬人勞工發生職災時連帶賠償（職安法 §25）。這一條保護的是人，也是公司。
- law: TW-331 · TW-332 · 公版：OSHA-01
- state: template · source: manufacturing-tw@0.1.0 · approved_by: — · date: —

### EQP-PAY-02 · 賣方保留所有權
- dimension: PAY
- position: 不接受附條件買賣；所有權於交機時移轉。
- fallback: 分期付款時接受附條件買賣，但約定付清時廠商於 [填寫：10] 個工作日內塗銷登記。
- walk_away: 已付款項超過 [填寫：80]% 仍保留所有權，且廠商可以因任何一期遲延取回設備。
- why: 附條件買賣經登記後可以對抗善意第三人（動產擔保交易法 §5、§26）；銀行融資時也會查。
- law: TW-326
- state: template · source: manufacturing-tw@0.1.0 · approved_by: — · date: —

### EQP-COMP-01 · 進口設備的出口管制
- dimension: 合規（COMP）
- position: 廠商負責取得出口國的出口許可；如需我方提供終端用途聲明，內容由我方確認據實填寫。
- fallback: —
- walk_away: 要求我方擔保設備不會被轉移或轉售到任何地方，且違反時廠商可以遠端停機。→ R4
- why: 終端用途聲明是你對出口國政府的陳述，寫錯的後果比合約違約嚴重。
- law: TW-335
- state: template · source: manufacturing-tw@0.1.0 · approved_by: — · date: —

---

*本檔由 AI 撰寫，不是法律意見。立場是建議起點，必須由公司有權限的人核准後才算數。*
