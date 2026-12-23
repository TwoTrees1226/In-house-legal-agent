---
file: playbook/contractor-dev-buy
contract_type: 外包開發、自由工作者、顧問
posture: buy
decision_type: buy.contractor
pack: saas-tw@0.1.0
---

# Playbook：外包開發與自由工作者（買方）

**這份是本包裡台灣法最「反直覺」的一份。** 兩個預設會在出事時咬人：

1. **付了錢，程式碼不一定是你的。** 出資聘請他人完成的著作，沒有約定時，著作人是受聘人，著作財產權也歸受聘人，出資人只能「利用」（TW-06）。很多新創的第一版產品是外包寫的，在募資盡職調查時才發現沒有權利移轉文件。
2. **叫「外包」不代表就是外包。** 如果公司規定工時、打卡、直接指揮監督、納入組織，勞動法上可能被認定為僱傭（TW-12），勞保、健保、勞退、資遣費都會回來。

**所有列都是 `state: template`。**

---

### CTR-IP-01 · 著作權歸屬
- dimension: IP
- position: 約定**以本公司為著作人**，著作財產權於完成時歸本公司享有；受聘人不對本公司及本公司授權之人行使著作人格權。
- fallback: 受聘人為著作人，但著作財產權全部讓與本公司，並承諾不行使著作人格權。
- walk_away: 沒有任何權利歸屬約定；或只寫「成果歸甲方」而未涵蓋原始碼、文件、設計檔。→ R2（對我方而言是取不到權利）
- why: 這一條缺了，整個產品的所有權在法律上是空的。
- law: TW-06 · TW-07（員工另依著作權法 §11）
- state: template · source: saas-tw@0.1.0 · approved_by: — · date: —

### CTR-IP-02 · 既有工具與開源元件
- dimension: IP · COMP
- position: 受聘人使用其既有程式或第三方元件，須事先列明；既有程式授權本公司永久、免費、可再授權使用；開源元件須列明授權條款，不得使用 [填寫：GPL、AGPL 等] 強傳染性授權於產品核心。
- fallback: 交付時提供軟體元件清單（SBOM）。
- walk_away: 交付物含未揭露的強傳染性開源元件。
- why: 一個 AGPL 元件就可能要求公開整個產品的原始碼。
- law: —
- state: template · source: saas-tw@0.1.0 · approved_by: — · date: —

### CTR-EMP-01 · 承攬還是僱傭
- dimension: EMP
- position: 約定以完成特定工作為目的、按成果或里程碑付款；受聘人自行決定工作時間、地點與方法，自備設備；本公司只就成果驗收，不考勤、不排班、不考核。
- fallback: 長期、全職投入的「外包」，改簽定期或不定期勞動契約。
- walk_away: 實際上每天打卡、由主管指揮、使用公司職稱，但簽外包合約。
- why: 判斷是看**實際運作**，不是看合約名稱。合約寫得再像承攬，實際上像員工就是員工。
- law: TW-12
- state: template · source: saas-tw@0.1.0 · approved_by: — · date: —

### CTR-CONF-01 · 保密與資安
- dimension: CONF
- position: 保密至合約終止後 3 年，營業秘密持續保密；不得將原始碼、憑證、客戶資料存放於個人雲端或個人設備；結束時返還並刪除，並出具確認。
- fallback: —
- walk_away: 外包人員可存取正式環境與客戶資料，卻沒有保密與資安條款。
- why: 營業秘密的「合理保密措施」包含對外包人員的約束（TW-28）。
- law: TW-28
- state: template · source: saas-tw@0.1.0 · approved_by: — · date: —

### CTR-PD-01 · 接觸個資時
- dimension: COMP
- position: 外包人員若會接觸客戶或員工個資，另簽個資處理條款：範圍、安全措施、不得複委託、外洩通知、結束後刪除。並以最小權限開通。
- fallback: —
- walk_away: 外包人員以共用帳號存取正式資料庫。
- why: 我方是委託者，有監督受託者的法定義務（TW-14）；這也是我方對客戶 DPA 的一環。
- law: TW-14
- state: template · source: saas-tw@0.1.0 · approved_by: — · date: —

### CTR-ACC-01 · 驗收與保固
- dimension: SLA · CHG
- position: 依里程碑交付，[填寫：10] 個工作日內驗收；交付後 [填寫：90] 日內發現的瑕疵免費修補。
- fallback: 保固 60 日。
- walk_away: 交付即視為驗收、無保固。
- why: 承攬人依民法負瑕疵擔保（TW-33），但把期間與方式寫清楚，比引用法條好用。
- law: TW-33
- state: template · source: saas-tw@0.1.0 · approved_by: — · date: —

### CTR-CHG-01 · 範圍變更
- dimension: CHG
- position: 範圍變更須書面（含電子郵件）確認，並載明費用與時程影響。
- fallback: —
- walk_away: 以口頭或 LINE 訊息不斷追加功能，最後對費用各說各話。
- why: 契約不需要書面就能成立（TW-23），LINE 裡一句「好，就這樣做」可能就是追加。
- law: TW-23
- state: template · source: saas-tw@0.1.0 · approved_by: — · date: —

### CTR-TERM-01 · 提前終止
- dimension: TERM
- position: 本公司得隨時以書面通知終止，就已完成部分按比例付款，並取得已完成部分的全部權利。
- fallback: —
- walk_away: 終止時須付全額。
- why: 承攬中，定作人本來就可以在完成前終止，但要賠償承攬人的損害（TW-11）；把計算方式約定好，避免爭議。
- law: TW-11
- state: template · source: saas-tw@0.1.0 · approved_by: — · date: —

### CTR-SUB-01 · 轉包
- dimension: ASGN
- position: 未經書面同意不得轉包。
- fallback: 同意轉包給列明的人員，受聘人對其行為負責，並確保權利歸屬條款延伸適用。
- walk_away: 受聘人可自由轉包，而轉包人沒有簽權利移轉。
- why: 轉包人寫的程式碼，權利歸轉包人，不會自動流到我們手上。
- law: TW-06
- state: template · source: saas-tw@0.1.0 · approved_by: — · date: —

### CTR-LIA-01 · 責任
- dimension: LIA
- position: 個人工作者：責任上限為本案報酬總額，故意或重大過失與違反保密、侵害第三人智財權除外。
- fallback: —
- walk_away: 要求個人工作者負無上限責任（不會被兌現，只會讓好人才不接案）。
- why: 對個人設過高的責任，實際上收不到，只會拖延簽約。
- law: TW-01
- state: template · source: saas-tw@0.1.0 · approved_by: — · date: —

### CTR-PAY-01 · 付款、扣繳與印花稅
- dimension: PAY
- position: 依里程碑付款；對個人給付時，請財務依所得類別辦理扣繳與二代健保補充保費 [待查核：現行扣繳率與費率]；紙本承攬契約依法貼用印花稅票；電子簽署能不能免貼仍未定（TW-20），請問會計師。
- fallback: —
- walk_away: —
- why: 扣繳是付款方的法定義務，漏掉的是公司。
- law: TW-20
- state: template · source: saas-tw@0.1.0 · approved_by: — · date: —

### CTR-NS-01 · 禁止招攬與競業
- dimension: KEY
- position: 合約期間及結束後 [填寫：12] 個月內，不得招攬本公司員工。
- fallback: —
- walk_away: 對個人工作者約定廣泛的離職後競業禁止，卻沒有補償。
- why: 對勞工的離職後競業禁止有法定要件與補償要求（TW-13）；對承攬人雖不直接適用，過度限制仍可能被認為顯失公平。
- law: TW-13 · TW-02
- state: template · source: saas-tw@0.1.0 · approved_by: — · date: —
