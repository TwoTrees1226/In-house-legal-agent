---
file: playbook/saas-subscription-sell
contract_type: SaaS 訂閱（我方條款）
posture: sell
decision_type: sell.subscription.standard / sell.subscription.negotiated
pack: saas-tw@0.1.0
---

# Playbook：自家 SaaS 訂閱條款（賣方）

**什麼時候用：** 客戶簽我方的訂閱條款、服務條款或訂購單＋一般條款。客戶要改條款時，逐列對照這裡。

**先講一件常被誤解的事：** 我方條款是「定型化契約」。即使對方是企業，民法 §247-1 仍可能讓顯失公平的條款無效（TW-02）。所以條款寫得越狠，越可能在真正需要時失效。本 playbook 的立場刻意寫在「台灣法院大概會承認」的範圍內。

**所有列都是 `state: template`，在你們的有權限者確認前，不能支持 GREEN。**

---

### SUB-LIA-01 · 責任上限
- dimension: liability & indemnification（LIA）
- position: 雙方對本合約所生一切責任，總額以**事故發生前 12 個月客戶已付費用**為上限。
- fallback: 上限提高到 24 個月費用；或對「資料外洩」另設獨立上限，為 12 個月費用的 [填寫：2–3] 倍。
- walk_away: 無上限；或上限的例外清單把資料外洩、保密義務、補償責任全部排除在上限之外（等於沒有上限）。→ R1
- why: 上限是 SaaS 唯一能讓單一客戶事故不拖垮公司的機制。上限越接近客戶付的錢，越容易被法院與客戶接受。
- law: TW-01（**故意或重大過失的責任不得預先免除**，所以上限條款一定要寫「但因故意或重大過失所致者不在此限」，不寫反而讓整條有被認定無效的風險）· TW-02
- state: template · source: saas-tw@0.1.0 · approved_by: — · date: —

### SUB-LIA-02 · 間接損害與所失利益
- dimension: LIA
- position: 雙方均不就間接、衍生、懲罰性損害及所失利益（含營業損失、商譽損失、資料重建以外的資料損失）負責，但故意或重大過失除外。
- fallback: 保留排除間接損害，但違反保密義務所生損害不受排除。
- walk_away: 我方須賠償客戶的所失利益且無上限。→ R1
- why: 台灣法下損害賠償預設包含「所失利益」（TW-05），不明文排除就會被算進去。
- law: TW-05 · TW-01
- state: template · source: saas-tw@0.1.0 · approved_by: — · date: —

### SUB-LIA-03 · 服務保證與瑕疵
- dimension: LIA
- position: 保證服務在訂閱期間實質符合當時公布的產品文件；違反時，我方的責任是**修正**，修正不了則客戶可終止並取回未使用期間的預付費用。除此之外不做其他明示或默示保證。
- fallback: 增加「不會故意植入惡意程式」與「不會在訂閱期間實質降低核心功能」兩項保證。
- walk_away: 保證服務「無錯誤、不中斷」，或保證符合客戶自行訂定、未經我方確認的規格。
- why: 修正＋退費是可以兌現的承諾；「無錯誤」是保證會違約。
- law: TW-01（排除條款不能涵蓋故意或重大過失）
- state: template · source: saas-tw@0.1.0 · approved_by: — · date: —

### SUB-SLA-01 · 可用率與服務抵扣
- dimension: service delivery & SLAs（SLA）
- position: 每月可用率 99.5%，排除預告維護、客戶原因與不可抗力；未達標時給服務抵扣，抵扣**為唯一救濟**，每月合計不超過當月費用 10%。
- fallback: 可用率 99.9%；抵扣上限提高到當月費用 25%；連續三個月未達標，客戶可終止並取回未使用期間預付費用。
- walk_away: 抵扣無上限；未達標即構成重大違約可請求損害賠償；或 SLA 套用到我方無法控制的第三方服務。
- why: 「唯一救濟」把 SLA 從無底洞變成可預測的成本。這個數字要問技術主管：**寫進合約前，先確認過去 12 個月實際可用率**。
- law: TW-04（抵扣在性質上接近違約金，過高時法院可酌減，但不要依賴酌減）
- state: template · source: saas-tw@0.1.0 · approved_by: — · date: —

### SUB-IP-01 · 平台與智慧財產
- dimension: IP ownership & licensing（IP）
- position: 平台、軟體、模型及其一切改良與衍生，智財權均屬我方；客戶僅取得訂閱期間內、非專屬、不可轉讓、不可再授權的使用權。客戶提供的回饋意見，我方得無償使用。
- fallback: 客戶回饋意見若含客戶營業秘密，排除在外。
- walk_away: 客戶取得任何平台元件的所有權或獨家權；客戶取得原始碼或要求原始碼託管。→ R2
- why: 平台是公司唯一的資產。客戶最常用「客製功能歸我們」把平台的一部分拿走。
- law: TW-06（若有客製開發，沒約定時著作財產權歸實際完成的一方，見 `contractor-dev-buy.md`）
- state: template · source: saas-tw@0.1.0 · approved_by: — · date: —

### SUB-IP-02 · 客戶資料與模型訓練
- dimension: IP · compliance（COMP）
- position: 客戶資料歸客戶。我方僅為提供、維護、保護及改善服務而使用。我方得使用**無從識別客戶及任何個人**的彙總統計資料改善服務。**未經客戶書面同意，不以客戶資料訓練提供給其他客戶的通用模型。**
- fallback: 刪除彙總統計資料的使用權（只在客戶非常在意時讓）。
- walk_away: 承諾我方任何系統紀錄、遙測資料也歸客戶所有且不得使用。
- why: 「不拿你的資料訓練模型」現在是賣點也是採購必問題，寫清楚比被問好。
- law: TW-18（特定目的外利用；「無從識別」的定義）
- state: template · source: saas-tw@0.1.0 · approved_by: — · date: —

### SUB-COMP-01 · 個資角色
- dimension: COMP
- position: 就客戶上傳的個人資料，客戶為委託者、我方為受託者，依附件 DPA 處理。
- fallback: 接受客戶的 DPA，但逐條對照 `dpa-processor.md`。
- walk_away: 合約把我方定性為和客戶同等地位的資料控制者，並要我方對客戶的蒐集合法性負責。
- why: 角色決定誰要對當事人告知、誰要負蒐集合法性的責任。
- law: TW-14
- state: template · source: saas-tw@0.1.0 · approved_by: — · date: —

### SUB-TERM-01 · 期間、續約與提前終止
- dimension: termination, auto-renewal, offboarding（TERM）
- position: 年約，自動續約一年，任一方得於到期前 30 日書面通知不續約。費用預付，提前終止不退費。
- fallback: 客戶得以 90 日前通知任意終止，退還未使用期間預付費用，但扣回因年約取得的折扣。
- walk_away: 客戶得隨時終止並全額退費；或我方不得不續約。
- why: 年約預收是 SaaS 現金流的根。退費條款請財務先算過。
- law: TW-10（若服務被認定為委任性質，實務對能否排除隨時終止權有爭議；寫清楚「終止時已付費用不退」的對價理由）
- state: template · source: saas-tw@0.1.0 · approved_by: — · date: —

### SUB-TERM-02 · 終止後的資料
- dimension: TERM · COMP
- position: 終止後 30 日內，客戶可匯出資料；屆期我方刪除客戶資料，備份依備份週期於 [填寫：90] 日內覆蓋。
- fallback: 匯出期延長到 60 日；應客戶要求出具刪除確認書。
- walk_away: 無期限保存客戶資料，或承諾立即刪除所有備份（做不到）。
- why: 寫一個做得到的刪除時程，比寫一個漂亮的「立即刪除」安全。
- law: TW-18（特定目的消失時應刪除）· TW-14（委託關係終止時個資的返還與刪除）
- state: template · source: saas-tw@0.1.0 · approved_by: — · date: —

### SUB-PAY-01 · 付款與逾期
- dimension: payment terms, currency, taxation（PAY）
- position: 發票開立後 30 日內付款，新臺幣計價，價格未含營業稅。逾期按年息 [填寫：5–10]% 計付遲延利息；逾期 30 日經書面催告仍未付，我方得暫停服務。
- fallback: 付款期限延長到 60 日（大型企業常見）；暫停服務前多給 15 日。
- walk_away: 付款期限超過 90 日，或客戶得不附理由暫扣款項。
- why: 暫停服務權是收款唯一有效的手段。約定利率不得超過年息 16%（TW-26）。應收款的請求權時效可能只有 2 年（TW-25），請財務盯帳齡。
- law: TW-26 · TW-25
- state: template · source: saas-tw@0.1.0 · approved_by: — · date: —

### SUB-PRICE-01 · 續約調價
- dimension: pricing volatility & escalators（PRICE）
- position: 續約時我方得調整價格，於到期前 60 日通知。
- fallback: 每年調幅不超過 [填寫：7]%。
- walk_away: 多年價格完全鎖定，且無因第三方成本（如雲端、AI 模型費用）大幅上漲而調整的機制。
- why: AI 功能的推論成本變動大，多年鎖價是隱形虧損。
- law: TW-27（情事變更只是最後防線，門檻高，不要依賴）
- state: template · source: saas-tw@0.1.0 · approved_by: — · date: —

### SUB-CHG-01 · 條款與服務變更
- dimension: change control & scope creep（CHG）
- position: 我方得更新服務內容與本條款，對客戶不利的重大變更於生效前 30 日通知；客戶不同意者得於生效前終止並取回未使用期間預付費用。
- fallback: 重大不利變更在當期訂閱期間內不適用於該客戶，續約時才適用。
- walk_away: 任何變更均須客戶書面同意（產品無法演進）。
- why: 單方變更權在定型化契約中容易被認為顯失公平（TW-02），**通知＋退場權**是讓它站得住的對價。
- law: TW-02
- state: template · source: saas-tw@0.1.0 · approved_by: — · date: —

### SUB-CONF-01 · 保密
- dimension: confidentiality & trade secrets（CONF）
- position: 雙向保密，至合約終止後 3 年；營業秘密在仍符合營業秘密要件期間持續保密。
- fallback: 延長到 5 年。
- walk_away: 單向保密只約束我方；或保密義務無期限且不排除公開資訊、獨立開發。
- why: 營業秘密要受保護，必須有「合理保密措施」，保密條款本身就是證據之一。
- law: TW-28
- state: template · source: saas-tw@0.1.0 · approved_by: — · date: —

### SUB-PUB-01 · 客戶名稱與商標
- dimension: publicity, co-marketing, brand usage（PUB）
- position: 我方得在客戶名單、官網列出客戶名稱與商標。
- fallback: 須經客戶事前書面同意（含電子郵件）。
- walk_away: 無（此項可讓）。
- why: 多數企業客戶會刪這條，不必為此花談判籌碼。
- law: —
- state: template · source: saas-tw@0.1.0 · approved_by: — · date: —

### SUB-FM-01 · 不可抗力
- dimension: force majeure & business continuity（FM）
- position: 天災、戰爭、政府行為、大規模網路中斷、及非因我方過失之第三方基礎設施重大中斷，雙方免責；持續逾 30 日，任一方得終止。
- fallback: 刪除「第三方基礎設施」，但保留天災與大規模網路中斷。
- walk_away: 我方須對雲端供應商的任何中斷負完全責任且無 SLA 上限。
- why: 雲端中斷是 SaaS 最可能遇到的「不可抗力」，客戶也最常主張它不算。
- law: —
- state: template · source: saas-tw@0.1.0 · approved_by: — · date: —

### SUB-ASGN-01 · 讓與
- dimension: assignment & subcontracting（ASGN）
- position: 我方因合併、收購、營業讓與或集團重組，得將本合約移轉，通知客戶即可；客戶移轉須經我方同意。我方得使用次處理者與分包商。
- fallback: 雙方在控制權變動時都只需通知；客戶對移轉給其直接競爭者有終止權。
- walk_away: 我方控制權變動須經客戶同意。→ R3（影響募資與併購）
- why: 一份需要客戶同意才能隨公司被收購的合約，在盡職調查時會被列為風險。
- law: TW-32
- state: template · source: saas-tw@0.1.0 · approved_by: — · date: —

### SUB-LAW-01 · 準據法與管轄
- dimension: governing law & dispute resolution（LAW）
- position: 中華民國法律；臺灣臺北地方法院為第一審管轄法院。
- fallback: 中華民國仲裁協會依其仲裁規則於臺北仲裁。
- walk_away: 外國法、外國法院或在台灣以外仲裁。→ R4（且觸發 E3，需外部律師）
- why: 管轄地點決定打官司的成本。對方若在台灣沒有財產，台灣判決也要評估能否在對方所在地執行。
- law: TW-21 · TW-22
- state: template · source: saas-tw@0.1.0 · approved_by: — · date: —

---

## 對消費者（B2C）銷售時

本 playbook 假設客戶是企業。若訂閱對象是個人消費者，以下會改變，且須另外處理：
- 消保法的定型化契約規範，包含審閱期與不利條款無效（TW-03）；
- 線上訂閱的七日解除權與其合理例外（TW-30）；
- 自動續約與扣款的告知方式。

這些情況請以 `sell.subscription.negotiated` 並 `legal_role: consent` 處理，或找外部律師。
