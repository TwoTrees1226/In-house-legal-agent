---
file: playbook/dpa-processor
contract_type: 個人資料委託處理約定（DPA），我方為受託者
posture: sell
decision_type: sell.dpa
pack: saas-tw@0.1.0
---

# Playbook：個資委託處理約定（我方為受託者）

**什麼時候用：** 客戶把它的員工、會員、消費者的個人資料放進我方系統，並要求簽 DPA 或在合約裡加個資條款。

**台灣法的骨架：** 個資法規定，受委託處理個資的一方，在委託範圍內「視同委託機關」；委託方則有義務**監督**受託者，監督項目列在施行細則（TW-14）。所以客戶的 DPA 不是刁難，是它在履行自己的法定義務。我們的策略是：**法定項目全部配合，超出法定項目的部分才談。**

下列每一列對應施行細則的一個監督項目，順序相同，方便和客戶的 DPA 逐條對。

**所有列都是 `state: template`。**

---

### DPA-SCOPE-01 · 處理範圍、類別、特定目的與期間
- dimension: COMP
- position: 以附表列明：個資類別、當事人類別、特定目的（提供本服務）、處理方式、期間（訂閱期間＋終止後匯出期）。
- fallback: 依客戶格式填寫，但內容以實際服務為準。
- walk_away: 範圍寫成「甲方指示之一切處理」而無附表。
- why: 範圍不清，日後任何使用都可能被說成超出委託範圍。
- law: TW-14
- state: template · source: saas-tw@0.1.0 · approved_by: — · date: —

### DPA-INS-01 · 依指示處理
- dimension: COMP
- position: 僅依客戶書面指示（含透過服務設定所為之指示）處理；指示違法時，我方通知客戶並得暫停執行。
- fallback: —
- walk_away: 我方須依客戶任何口頭指示處理，且不得拒絕違法指示。
- why: 受託者若超出指示處理，就變成自己蒐集利用，要自負責任。
- law: TW-14
- state: template · source: saas-tw@0.1.0 · approved_by: — · date: —

### DPA-SEC-01 · 安全維護措施
- dimension: COMP
- position: 依我方公布的資安措施文件執行，並維持不低於簽約時的保護水準。
- fallback: 附上客戶的資安要求附件，但只承諾我方**已經做到**的項目，其餘列為改善計畫並載明時程。
- walk_away: 承諾符合客戶不時修訂的資安規範（R3），或聲明持有未取得的認證（S2）。
- why: 個資法要求「適當」安全措施（TW-16），不是要求做到客戶清單上的每一項。
- law: TW-16
- state: template · source: saas-tw@0.1.0 · approved_by: — · date: —

### DPA-SUB-01 · 複委託（次處理者）
- dimension: assignment & subcontracting（ASGN）
- position: 客戶概括同意我方使用公布清單上的次處理者（例如雲端主機商）；新增或更換時 30 日前通知，客戶有合理理由反對而無法解決時，得終止受影響服務並取回預付費用。
- fallback: 通知期延長到 45 日。
- walk_away: 每一家次處理者都須事前個別書面同意（雲端架構無法運作）。
- why: 施行細則要求約定「複委託的受託者」，清單＋通知＋退場就是約定方式。
- law: TW-14
- state: template · source: saas-tw@0.1.0 · approved_by: — · date: —

### DPA-BRE-01 · 違反時的通知與補救
- dimension: COMP
- position: 知悉個資被竊取、竄改、毀損、滅失或洩漏後，**無不當遲延**通知客戶，至遲於確認後 [填寫：48] 小時內，並提供當時已知的事實、影響範圍與補救措施，後續持續更新。
- fallback: 確認後 24 小時內初步通知。
- walk_away: 「疑似」事件即須在數小時內通知並提出完整鑑識報告；或通知後的一切處理費用無上限由我方負擔。→ S2、R1
- why: 2025 年個資法修正新增外洩通知義務（TW-17），客戶自己有對當事人的通知期限，所以會要求我們更快。承諾一個團隊**半夜也做得到**的數字。
- law: TW-17 [待查核：施行日與子法]· TW-14
- state: template · source: saas-tw@0.1.0 · approved_by: — · date: —

### DPA-RES-01 · 客戶保留指示的事項
- dimension: COMP
- position: 客戶保留的指示事項（例如不得傳輸至特定地區、特定欄位須加密）以附表列明。
- fallback: —
- walk_away: 保留事項寫成概括的「其他甲方認為必要之事項」。
- why: 這是施行細則的監督項目之一；寫清楚才有界線。
- law: TW-14
- state: template · source: saas-tw@0.1.0 · approved_by: — · date: —

### DPA-RET-01 · 終止後返還與刪除
- dimension: TERM
- position: 同 `SUB-TERM-02`：30 日匯出期，屆期刪除，備份依週期覆蓋。
- fallback: 出具刪除確認書。
- walk_away: 承諾立即刪除所有備份。
- why: 施行細則明列委託終止後個資載體的返還與刪除。
- law: TW-14 · TW-18
- state: template · source: saas-tw@0.1.0 · approved_by: — · date: —

### DPA-AUD-01 · 監督與稽核
- dimension: AUD
- position: 每年一次以問卷與文件說明；客戶依法須監督者，我方合理配合。
- fallback: 同 `CPP-AUD-01` 的到場稽核條件。
- walk_away: 不預告到場、無次數限制。→ S2
- why: 客戶有監督義務，我們要給它一個「履行監督」的方式，而不是給它無限稽核權。
- law: TW-14
- state: template · source: saas-tw@0.1.0 · approved_by: — · date: —

### DPA-XB-01 · 資料存放地與跨境傳輸
- dimension: COMP
- position: 資料存放於 [填寫：雲端區域]；變更存放地區時事前通知；遵守主管機關依個資法所為之傳輸限制。
- fallback: 承諾主要資料存放於指定區域，但支援與維運存取可能來自其他地區，並列明。
- walk_away: 承諾資料絕不離開台灣，而我方實際架構做不到。→ R2
- why: 台灣目前沒有一般性的跨境傳輸許可制度，但特定行業主管機關可以限制（TW-15）。做不到的在地化承諾是確定會違約的條款。
- law: TW-15
- state: template · source: saas-tw@0.1.0 · approved_by: — · date: —

### DPA-DSR-01 · 協助當事人行使權利
- dimension: COMP
- position: 我方以服務功能或合理協助，配合客戶回應當事人查詢、更正、刪除等請求；超出服務功能的大量協助可另行收費。
- fallback: 一定次數內免費。
- walk_away: 由我方直接回應當事人。
- why: 對當事人負責的是客戶；我方直接回應可能越權。
- law: TW-14 · TW-18
- state: template · source: saas-tw@0.1.0 · approved_by: — · date: —

### DPA-LIA-01 · 責任
- dimension: LIA
- position: DPA 所生責任適用主約的責任上限（含資料外洩的倍數上限，若有）。
- fallback: DPA 責任另設上限，為 12 個月費用的 [填寫：3] 倍。
- walk_away: DPA 責任獨立且無上限。→ R1
- why: 客戶常把無上限責任藏在 DPA 裡，因為業務只看主約。
- law: TW-01
- state: template · source: saas-tw@0.1.0 · approved_by: — · date: —

### DPA-SENS-01 · 特種個資
- dimension: COMP
- position: 客戶不得上傳病歷、醫療、基因、性生活、健康檢查、犯罪前科等特種個資，除非另以書面約定。
- fallback: —
- walk_away: 客戶預期大量上傳特種個資，但合約未調整措施與責任。→ R2
- why: 特種個資原則上不得蒐集處理利用，例外要件嚴格（個資法 §6）。
- law: TW-18
- state: template · source: saas-tw@0.1.0 · approved_by: — · date: —
