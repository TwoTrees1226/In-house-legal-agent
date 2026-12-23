---
file: playbook/vendor-saas-buy
contract_type: 採購 SaaS 工具、軟體授權、雲端服務
posture: buy
decision_type: buy.saas / buy.cloud_infra
pack: saas-tw@0.1.0
---

# Playbook：採購 SaaS 與雲端（買方）

**現實先講清楚：** 大部分雲端工具的條款不能談。所以這份 playbook 的重點不是「怎麼改條款」，而是三件事：

1. **這個工具會碰到誰的個資？** 碰到客戶的個資，我方就是委託者，有監督義務（TW-14）。
2. **怎麼離開？** 續約日、匯出方式、價格調整。
3. **對它的依賴有多深？** 它掛了，我們對客戶的 SLA 會不會跟著違約。

可以談的（較大金額、在地廠商、企業方案），才逐列對照。

**所有列都是 `state: template`。**

---

### VND-DATA-01 · 這個工具會處理客戶的個資嗎
- dimension: COMP
- position: 會處理客戶個資的工具，簽約前須取得廠商的 DPA 或資料處理條款，並列入我方對客戶公布的次處理者清單。
- fallback: 廠商只有標準線上 DPA 時，確認它涵蓋：處理範圍、安全措施、次處理者、外洩通知、終止後刪除。
- walk_away: 沒有任何資料處理條款，卻要放入客戶個資。
- why: 我方對客戶承諾了 DPA（`dpa-processor.md`），採購的每一個工具都要撐得起這些承諾。這條是買方 playbook 最重要的一列。
- law: TW-14
- state: template · source: saas-tw@0.1.0 · approved_by: — · date: —

### VND-AI-01 · AI 工具與我方資料
- dimension: IP · COMP
- position: 廠商不得以我方或我方客戶的資料訓練其模型；輸出內容的權利歸我方。
- fallback: 使用企業方案中「預設不用於訓練」的設定，並保存設定截圖與當時條款版本。
- walk_away: 條款允許廠商以我方輸入訓練模型，且我方要輸入客戶資料或原始碼。→ R2
- why: 一個員工把客戶資料貼進免費 AI 工具，就可能違反我方對客戶的 DPA。這也是內部指引的重點。
- law: TW-18
- state: template · source: saas-tw@0.1.0 · approved_by: — · date: —

### VND-TERM-01 · 自動續約
- dimension: TERM
- position: 年約可不續約；**簽約當天就把「不續約通知截止日」寫進行事曆**，指定負責人。
- fallback: 接受自動續約，但通知期不超過 30 日。
- walk_away: 自動續約超過 1 年且無退場機會。→ R3
- why: 通知期是在「開始」那天錯過的，不是到期那天。
- law: TW-25
- state: template · source: saas-tw@0.1.0 · approved_by: — · date: —

### VND-EXIT-01 · 退場與資料匯出
- dimension: TERM
- position: 終止後至少 30 日可匯出資料，格式為通用格式。
- fallback: 確認匯出功能在訂閱期間隨時可用，並每季實際匯出一次。
- walk_away: 核心系統（例如帳務、客戶資料庫）沒有任何匯出方式。
- why: 換不掉的工具，在續約時沒有議價能力。
- law: —
- state: template · source: saas-tw@0.1.0 · approved_by: — · date: —

### VND-PRICE-01 · 價格調整
- dimension: PRICE
- position: 續約調價上限 [填寫：7]%，或提前 60 日通知。
- fallback: 鎖定首期價格，續約價另談。
- walk_away: 期間內廠商得隨時單方調價。
- why: 按用量計費的雲端與 AI 服務，帳單可以在一個月內翻倍；請設定用量警示。
- law: TW-02
- state: template · source: saas-tw@0.1.0 · approved_by: — · date: —

### VND-LIA-01 · 廠商的責任上限
- dimension: LIA
- position: 接受廠商以 12 個月費用為上限；但資料外洩與違反保密的責任應有較高上限。
- fallback: 接受廠商標準條款，在接受紀錄寫明「廠商資料外洩時，我方對客戶的責任可能高於廠商對我方的責任」。
- walk_away: 廠商排除一切責任（包含故意或重大過失）。
- why: 我方對客戶的責任上限，和廠商對我方的上限之間的落差，就是我方自己吞的風險。不一定要消除，但要知道有多大。
- law: TW-01
- state: template · source: saas-tw@0.1.0 · approved_by: — · date: —

### VND-SLA-01 · 關鍵依賴
- dimension: SLA · FM
- position: 支撐我方對客戶 SLA 的服務（主機、資料庫、驗證、寄信），其 SLA 不得低於我方對客戶的承諾。
- fallback: 有備援方案或多區域部署，並記錄在營運持續計畫。
- walk_away: 我方對客戶承諾 99.9%，而單一關鍵依賴只承諾 99.5% 且無備援。
- why: 上游的 SLA 是我方 SLA 的天花板。
- law: —
- state: template · source: saas-tw@0.1.0 · approved_by: — · date: —

### VND-LAW-01 · 外國準據法
- dimension: LAW
- position: 金額 ≤ buy 的 X、不可協商的標準條款：依 `reserved.md` R4 的採購端校正，留一筆 X1 接受紀錄即可。
- fallback: 金額較大：要求台灣法或至少台灣管轄；廠商不接受時，由 CEO 依 R4 決定。
- walk_away: —
- why: 為每一個國際雲端工具都升級到 CEO，是讓權限表被繞過的最快方式。
- law: TW-21 · TW-22
- state: template · source: saas-tw@0.1.0 · approved_by: — · date: —

### VND-ACCT-01 · 帳號與付款
- dimension: PAY
- position: 以公司名義、公司信箱與公司卡註冊；管理員至少兩人。
- fallback: —
- walk_away: 員工以個人信箱或個人卡為公司註冊核心工具。
- why: 員工離職時，帳號和資料會跟著走。點「我同意」那一刻，公司就成立了契約（TW-23）。
- law: TW-23 · TW-24
- state: template · source: saas-tw@0.1.0 · approved_by: — · date: —
