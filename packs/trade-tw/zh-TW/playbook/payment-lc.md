---
file: playbook/payment-lc
contract_type: 付款條件、信用狀、放帳、匯款
posture: both
decision_type: credit.open_account / finance.lc
pack: trade-tw@0.1.0
language: zh-TW
---

# Playbook：付款、信用狀與放帳

貿易商的利潤通常只有幾個百分點，一筆收不回的貨款可以吃掉一整年的利潤。這份 playbook 不談「誰的條款」，談**錢在什麼時候、經過誰、到哪個帳戶**。

**所有列都是 `state: template`。**

---

### PAY-TERM-01 · 付款方式的階梯
- dimension: PAY
- position: 依客戶的信用與往來紀錄，選下面最上面那一級：
  1. 全額預付（T/T in advance）
  2. 訂金 [填寫：30]% ＋ 出貨前或見提單副本付清
  3. 即期信用狀（由我方可以接受的銀行開立或保兌）
  4. 付款交單（D/P）
  5. 放帳（O/A）在核准額度內，有輸出保險或擔保
  6. 放帳，沒有保險 → `credit.open_account`
- fallback: 新客戶第一筆至少第 2 級；往來 [填寫：12] 個月、無逾期後，才考慮第 5 級。
- walk_away: 新客戶、沒有保險、沒有擔保，直接放帳。→ S2
- mirror: IMP-PAY-01 · LOG-RELEASE-01
- why: 付款方式決定了「貨走了、錢沒來」時，我們還剩下什麼籌碼。D/P 讓銀行握著單據，放帳則什麼都沒有。
- law: TW-25
- state: template · source: trade-tw@0.1.0 · approved_by: — · date: —

### PAY-CREDIT-01 · 放帳額度
- dimension: PAY
- position: 每一個客戶的放帳額度，由財務依 `authority.toml` 的 `credit.open_account` 核准，並寫在客戶主檔；額度包含**已出貨未收款加上已接單未出貨**；任何一筆會讓客戶超過額度的訂單，先停在業務端。
- fallback: 投保輸出保險（例如中國輸出入銀行的輸出信用保險），額度以保險核定的額度為上限。
- walk_away: 沒有核准的額度就出貨。
- mirror: —
- why: 單筆金額都不大，但累積起來就是一個客戶倒帳時的總損失。額度是公司層級的決定，不是業務的。
- law: TW-25 · TW-131
- state: template · source: trade-tw@0.1.0 · approved_by: — · date: —

### PAY-LC-01 · 收到信用狀（我方是受益人）
- dimension: PAY
- position: 收到信用狀當天就逐條檢查：開狀銀行可以接受、適用 UCP 600、到期地點在台灣、最後裝船日與有效期可以做到、單據我們**自己能取得**；有「軟條款」就要求修改後才出貨。
- fallback: 開狀銀行風險高時，請台灣的銀行保兌。
- walk_away: 信用狀有軟條款（例如要買方或其代表簽發的檢驗證明、要買方另行通知才生效），而沒有修改就出貨。
- mirror: —
- why: 信用狀只看單據，不看貨。單據有一個字不符，銀行就可以拒付；軟條款讓買方可以決定我們能不能拿到錢，那就不是信用狀了。
- law: TW-130
- state: template · source: trade-tw@0.1.0 · approved_by: — · date: —

### PAY-LC-02 · 開出信用狀（我方是申請人）
- dimension: PAY
- position: 要求的單據要能證明我們真的拿到了我們要的貨：第三方檢驗證明（AQL 依 OEM-AQL-01）、原產地證明、全套正本提單、保險單（我方投保時除外）；最後裝船日配合我們對下游的交期。
- fallback: —
- walk_away: —
- mirror: OEM-AQL-01 · EXP-INCO-01
- why: 銀行對單據相符就要付款，不管貨物實際上如何。我們能控制的，只有開狀時要求哪些單據。
- law: TW-130
- state: template · source: trade-tw@0.1.0 · approved_by: — · date: —

### PAY-BANK-01 · 收款帳戶變更
- dimension: PAY
- position: 合約寫明供應商的收款帳戶；**任何變更收款帳戶的通知，都要用合約上原有的電話（不是新郵件裡的電話）打給對方已知的聯絡人確認**，確認後由財務主管核准才付款。對買方也發出同樣的提醒：我方不會以電子郵件變更收款帳戶。
- fallback: —
- walk_away: 只憑一封電子郵件、LINE 或 WeChat 訊息就改帳戶付款。→ S2
- mirror: —
- why: 「供應商說換銀行了」是貿易商最常見的詐騙。錢一旦匯到詐騙帳戶，幾乎追不回來，而且依約我們通常仍要再付一次。
- law: TW-25
- state: template · source: trade-tw@0.1.0 · approved_by: — · date: —

### PAY-DEP-01 · 預付款與訂金（我方付款時）
- dimension: PAY
- position: 預付或訂金不超過訂單金額的 [填寫：30]%；超過時要求供應商提供銀行的預付款保證（advance payment guarantee）或改用信用狀。
- fallback: 新供應商分批付款，見出貨前檢驗合格後再付下一期。
- walk_away: 新供應商要求 100% 預付，沒有任何保證。
- mirror: IMP-PAY-01
- why: 預付款是我們給供應商的無擔保借款。
- law: TW-25
- state: template · source: trade-tw@0.1.0 · approved_by: — · date: —

### PAY-CUR-01 · 幣別與匯率
- dimension: PRICE
- position: 買與賣用同一個幣別；不同幣別時，財務決定是否做避險；報價有效期不超過 [填寫：30] 日。
- fallback: 約定匯率超過 ±[填寫：3]% 時，雙方重新議價。
- walk_away: —
- mirror: EXP-PRICE-01 · IMP-PRICE-01
- why: 美元進、台幣出，三個月的匯差就可能超過毛利。
- law: —
- state: template · source: trade-tw@0.1.0 · approved_by: — · date: —

### PAY-LATE-01 · 逾期利息與停止出貨
- dimension: PAY
- position: 逾期付款按年息 [填寫：%] 計算遲延利息；任何一筆逾期超過 [填寫：15] 日，我方可以暫停其他訂單的出貨。
- fallback: 只約定暫停出貨的權利。
- walk_away: —
- mirror: —
- why: 沒有約定利率時，台灣法下的法定利率是年息 5%（民法 §203）；約定才能更高，但約定利率超過年息 16% 的部分無效（民法 §205，2021 年修正）。暫停出貨的權利要先寫在合約裡，否則我們自己可能構成違約。
- law: TW-26
- state: template · source: trade-tw@0.1.0 · approved_by: — · date: —

### PAY-LIM-01 · 請求權時效
- dimension: PAY
- position: 收款管理系統對每一筆應收帳款，在到期後 [填寫：18] 個月內發出提醒；逾期 [填寫：90] 日的，決定是否委外催收或提起仲裁、訴訟。
- fallback: —
- walk_away: —
- mirror: —
- why: 商人、製造人、手工業人所供給之商品的價金請求權，在台灣法下是兩年短期時效（民法 §127 ⑧）。國外的時效不同，但多數也不長。
- law: TW-25
- state: template · source: trade-tw@0.1.0 · approved_by: — · date: —

---

*本檔由 AI 撰寫，不構成法律意見。*
