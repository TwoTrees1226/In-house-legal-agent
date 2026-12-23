---
file: playbook/customer-paper-sell
contract_type: 客戶的合約或採購條款（企業採購、集團一般採購條件）
posture: sell
decision_type: sell.customer_paper
pack: saas-tw@0.1.0
---

# Playbook：客戶的採購合約（賣方）

**什麼時候用：** 客戶說「請用我們的合約」或「本公司採購一般條款」。大企業、金控、上市櫃公司幾乎都會這樣。

**第一件事，先判斷它是什麼。** 企業的採購條款大多是為**買貨或發包工程**寫的（買賣、承攬），拿來套 SaaS 訂閱會出現大量不合身的條款：驗收、交貨、逾期罰款、所有權移轉。這些條款不是「對方故意刁難」，是「文件類型不對」。最有效的一招通常不是逐條改，而是加一條**適用順序**。

**所有列都是 `state: template`。**

---

### CPP-TYPE-01 · 適用順序（最先談這條）
- dimension: change control（CHG）
- position: 加一條：「本合約與我方服務條款、服務說明、DPA 不一致時，關於服務內容、服務水準、智財、資料與責任上限之事項，以我方文件為準。」
- fallback: 只就「服務水準、智財、責任上限」三項以我方文件為準。
- walk_away: 客戶條款完全優先，且我方文件只當參考附件。→ 回到逐條審，通常會觸發 R1、R2
- why: 一條適用順序可以一次處理掉二十條不合身的條款，也讓業務少談兩週。
- law: —
- state: template · source: saas-tw@0.1.0 · approved_by: — · date: —

### CPP-LIA-01 · 責任與補償
- dimension: LIA
- position: 同 `SUB-LIA-01`：以 12 個月費用為上限、排除間接損害，故意或重大過失除外。
- fallback: 24 個月費用；資料外洩另設倍數上限。
- walk_away: 「乙方應賠償甲方因此所受之一切損害（含律師費）」且無上限；或補償範圍涵蓋客戶自己的過失。→ R1
- why: 採購條款最常見的寫法就是無上限的「一切損害」。不改，等於用一年幾十萬的訂閱費，擔保客戶整個業務。
- law: TW-01 · TW-05
- state: template · source: saas-tw@0.1.0 · approved_by: — · date: —

### CPP-PEN-01 · 逾期罰款與違約金
- dimension: refunds, clawbacks, penalties（REF）
- position: 訂閱服務不適用逾期交貨罰款；SLA 只以服務抵扣處理。
- fallback: 若有客製開發或導入里程碑，逾期違約金按日 [填寫：千分之一] 計，總額以該里程碑金額的 [填寫：10]% 為上限。
- walk_away: 按日計罰、無上限；或違約金之外仍可請求全部損害賠償（懲罰性違約金）。→ R1
- why: 違約金過高法院可以酌減（TW-04），但酌減要打官司，不是談判的時候可以依賴的保護。
- law: TW-04
- state: template · source: saas-tw@0.1.0 · approved_by: — · date: —

### CPP-IP-01 · 「工作成果歸甲方」
- dimension: IP
- position: 只有**專為客戶製作、且不含平台共用元件**的交付物（例如客戶專屬報表設定、客製文件）歸客戶；平台、通用功能、工具、know-how 歸我方。
- fallback: 客製模組的著作財產權歸客戶，但我方保留非專屬、永久的使用與改作權，可用於其他客戶的通用功能。
- walk_away: 一切工作成果（含平台改良）歸客戶，或客戶取得原始碼。→ R2
- why: 這是 SaaS 公司最容易在不知不覺中把平台送出去的條款。
- law: TW-06
- state: template · source: saas-tw@0.1.0 · approved_by: — · date: —

### CPP-ACC-01 · 驗收
- dimension: CHG · PAY
- position: 訂閱服務於開通帳號時視為交付，不另行驗收。客製開發：交付後 [填寫：10] 個工作日內未以書面具體指出不符規格之處，視為驗收合格。
- fallback: 驗收期延長到 20 個工作日；可有一次複驗。
- walk_away: 驗收標準由客戶單方認定、沒有期限，且付款以驗收為條件。
- why: 沒有期限的驗收，等於客戶可以無限期不付款。
- law: TW-33（承攬的瑕疵擔保與發見期間）
- state: template · source: saas-tw@0.1.0 · approved_by: — · date: —

### CPP-PAY-01 · 付款期限
- dimension: PAY
- position: 發票後 30 日。
- fallback: 月結 60 日（大型企業的常態，通常要接受）。
- walk_away: 超過 90 日；或付款以「客戶的客戶付款」為條件。
- why: 年度預付是訂閱的現金流基礎；被拖到季付加 90 天，等於給客戶無息貸款。
- law: TW-25（時效）· TW-26
- state: template · source: saas-tw@0.1.0 · approved_by: — · date: —

### CPP-AUD-01 · 稽核權
- dimension: audit & financial transparency（AUD）
- position: 每年一次，以書面問卷、我方提供的資安文件與第三方報告（若有）回覆。
- fallback: 每年至多一次到場稽核，30 日前通知，費用由客戶負擔，不得接觸其他客戶資料。
- walk_away: 不預告到場稽核；或允許客戶對正式環境做滲透測試。→ S2
- why: 到場稽核一次的人力成本可能超過一年的合約利潤。
- law: TW-34（金融機構客戶的委外規範可能要求主管機關查核權，那屬 R5）
- state: template · source: saas-tw@0.1.0 · approved_by: — · date: —

### CPP-REF-01 · 引用可單方修改的文件
- dimension: CHG
- position: 只受簽約時版本拘束；後續修訂須經我方書面同意。
- fallback: 後續修訂須通知我方，我方不同意者得終止並取回預付費用。
- walk_away: 「乙方應遵守甲方供應商行為準則、資安規範及其不時修訂」，無通知、無退場。→ R3
- why: 這種條款把未來任何義務都先簽了。
- law: TW-02
- state: template · source: saas-tw@0.1.0 · approved_by: — · date: —

### CPP-TERM-01 · 終止
- dimension: TERM
- position: 任一方違約，經書面通知 30 日內未改正，他方始得終止。
- fallback: 客戶得以 90 日前通知任意終止，退還未使用期間預付費用。
- walk_away: 客戶得因「任何違約」立即終止並請求返還全部已付費用。
- why: 改正期間是讓小問題不變成解約的關鍵。
- law: TW-10 · TW-11
- state: template · source: saas-tw@0.1.0 · approved_by: — · date: —

### CPP-EMP-01 · 人員條款與駐點
- dimension: employment liability pass-through（EMP）· key personnel（KEY）
- position: 我方人員由我方指揮監督；客戶得基於合理理由要求更換人員。
- fallback: 指定關鍵人員，但離職、疾病等不可歸責原因可替換。
- walk_away: 我方工程師駐點並由客戶指揮、排班、考核。
- why: 客戶直接指揮我方人員，可能被認定為實質派遣或僱傭關係，勞動法上的責任會跟著來。
- law: TW-12
- state: template · source: saas-tw@0.1.0 · approved_by: — · date: —

### CPP-CONF-01 · 保密
- dimension: CONF
- position: 雙向保密，同 `SUB-CONF-01`。
- fallback: 接受客戶的保密條款，但要求改為雙向。
- walk_away: 只有我方負保密義務，且違反時有高額違約金。
- why: 單向保密在我方要給客戶看產品路線圖、資安文件時，等於沒有保護。
- law: TW-28
- state: template · source: saas-tw@0.1.0 · approved_by: — · date: —

### CPP-INS-01 · 保險要求
- dimension: LIA
- position: 只承諾我方實際投保的險種與金額。
- fallback: 簽約後 [填寫：90] 日內補足要求的保險。
- walk_away: 承諾我方沒有、也買不到的保險（例如超高額網路責任險）。
- why: 保險承諾是事實陳述，不實就是違約。請財務先確認現有保單。
- law: —
- state: template · source: saas-tw@0.1.0 · approved_by: — · date: —

### CPP-LAW-01 · 準據法與管轄
- dimension: LAW
- position: 中華民國法律，臺灣臺北地方法院。
- fallback: 客戶所在地的台灣地方法院。
- walk_away: 外國法、外國法院或外國仲裁（常見於外商在台子公司用總部的合約）。→ R4、E3
- why: 同 `SUB-LAW-01`。
- law: TW-21 · TW-22
- state: template · source: saas-tw@0.1.0 · approved_by: — · date: —

### CPP-TAX-01 · 紙本合約與印花稅
- dimension: PAY
- position: 以電子簽章簽署。
- fallback: 紙本簽署時，若合約性質含承攬（例如客製開發），依法貼用印花稅票，並約定由誰負擔。
- walk_away: —
- why: 電子簽章解決用印流程。書立承攬契據要貼印花稅；電子方式簽署能不能免貼仍未定（TW-20），要省這筆稅之前請會計師確認。
- law: TW-20 · TW-19
- state: template · source: saas-tw@0.1.0 · approved_by: — · date: —

---

## 兩種要直接升級的客戶

- **政府機關、公立學校、公營事業**：適用政府採購法，契約範本與罰則大多不可談。→ R5（TW-35）
- **銀行、保險、證券、電子支付**：客戶受金融監理機關的委外規範拘束，會要求主管機關查核權、資料存放地、終止後移轉協助。→ R5（TW-34）
