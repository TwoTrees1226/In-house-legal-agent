---
file: playbook/consumer-terms-sell
contract_type: 網路購物條款（對消費者）
posture: sell
decision_type: consumer.terms_change / consumer.order_cancel / consumer.prepaid_or_subscription
pack: ecommerce-tw@0.1.0
language: zh-TW
public_model: 零售業等網路交易定型化契約應記載及不得記載事項（EC-07）；通訊交易解除權合理例外情事適用準則（EC-04）；零售業等商品（服務）禮券定型化契約應記載及不得記載事項（EC-15）
written_by: Claude (AI)
---

# Playbook：網路購物條款（對消費者）

這份不是談判稿，是**寫在官網上、對所有消費者生效的條款**。它的底線由主管機關公告：

- **應記載事項**即使沒寫，也自動成為契約內容；
- **不得記載事項**寫了也無效；
- 限期不改正，主管機關可按次處罰（消保法第 17 條、第 56 條之 1，EC-06、EC-09）。

所以這份 playbook 的 `fallback` 指的是「在法律之上，我們願意多給消費者多少」，那是商業決定；`walk_away` 指的是「寫了會無效或被罰的寫法」。

**每一列都是 `state: template`。**

## 公告事項對照表

主管機關公告的「零售業等網路交易定型化契約應記載及不得記載事項」（經濟部 2010 年 6 月 21 日公告、2011 年 1 月 1 日生效；2016 年 7 月 15 日修正第 5 點、同年 10 月 1 日生效；2022 年 8 月 27 日起由數位發展部主管）共 14 項應記載、8 項不得記載。下表是摘要，不是原文；上線前請對照原文（EC-07）。

| 公告事項 | 摘要 | 本檔對應列 |
|---|---|---|
| 應記載 1 | 企業名稱、負責人、電話、電子郵件、營業地址 | CON-ID-01 |
| 應記載 2 | 條款有疑義時，作有利於消費者的解釋 | CON-ID-01 |
| 應記載 3 | 網頁上的商品名稱、價格、規格等資訊為契約內容 | CON-ADV-01 |
| 應記載 4 | 雙方同意以電子文件作為意思表示 | CON-ID-01 |
| 應記載 5 | 契約成立前提供確認機制；成立後確實履行 | CON-FORM-01、CON-PRICE-01 |
| 應記載 6 | 可就特定商品設單次購買數量上限 | CON-FORM-01 |
| 應記載 7 | 提供交付地點與方式供選擇 | CON-DEL-01 |
| 應記載 8 | 說明付款方式；涉及小額信用貸款等須主動揭露 | CON-PAY-01 |
| 應記載 9 | 寫明運費與負擔方式，未寫則由企業負擔 | CON-FEE-01 |
| 應記載 10 | 退貨與解除契約依消保法第 19 條 | CON-RET-01、CON-EXC-01 |
| 應記載 11 | 依法保護個資 | 見 `privacy-notice.md` |
| 應記載 12 | 知悉帳號被冒用時，立即暫停交易與使用 | CON-ACC-01 |
| 應記載 13 | 維持交易系統合理安全 | CON-ACC-01 |
| 應記載 14 | 消費爭議處理方式與聯絡管道 | CON-DSP-01 |
| 不得記載 1、2 | 拋棄或限制個資權利；超出契約目的使用個資 | 見 `privacy-notice.md` |
| 不得記載 3 | 企業可單方變更商品規格、產地、配件或條款 | CON-CHG-01 |
| 不得記載 4 | 企業可任意解除或終止契約，並預先免責 | CON-PRICE-01 |
| 不得記載 5 | 消費者拋棄或限制法定解除、終止權 | CON-RET-01 |
| 不得記載 6 | 廣告「僅供參考」 | CON-ADV-01 |
| 不得記載 7 | 以企業的電子交易紀錄為唯一證據 | CON-DSP-01 |
| 不得記載 8 | 排除消保法第 47 條或民事訴訟法第 436 條之 9 的小額訴訟管轄 | CON-LAW-01 |

---

### CON-ID-01 · 身分揭露、解釋原則與電子文件
- dimension: COMP
- position: 條款首段寫明公司全名、負責人、客服電話、電子郵件、營業地址；寫「條款有疑義時，作有利於消費者之解釋」；寫雙方同意以電子文件為意思表示。
- fallback: —
- walk_away: 只留表單、不留電話或地址；或寫「本公司保有最終解釋權」。
- why: 這三項是應記載事項，不寫也算數；「最終解釋權」和有利消費者解釋正面衝突，寫了只會讓人覺得不專業。
- law: EC-07 · EC-06
- state: template · source: ecommerce-tw@0.1.0 · approved_by: — · date: —

### CON-FORM-01 · 下單確認機制與購買上限
- dimension: COMP
- position: 結帳最後一步顯示商品、數量、單價、運費、總額與付款方式，消費者按下確認後才送出；送出後寄發訂單通知。熱賣或限量商品在商品頁寫明每筆訂單購買上限。
- fallback: —
- walk_away: 沒有確認頁、一鍵下單直接扣款；或在消費者下單後才告知數量上限並片面刪減。
- why: 確認機制是應記載事項第 5 點；限購要在下單前告知才有用（應記載 6）。
- law: EC-07
- state: template · source: ecommerce-tw@0.1.0 · approved_by: — · date: —

### CON-PRICE-01 · 標錯價與取消已成立的訂單
- dimension: REF
- position: 不在條款寫「本公司保留接受訂單與否之權利」或「訂單須經確認始成立」來作為任意取消的依據。標錯價時，逐案判斷：價格錯誤是否明顯到一般人都看得出來、是否有人大量下單、我方是否有過失，再由執行長與法務窗口決定（`consumer.order_cancel`）。
- fallback: 決定不出貨時，主動通知、全額退款、提供補償（折價券或差額優惠），並留下判斷紀錄。
- walk_away: 一律以條款取消所有訂單而不逐案評估；或取消後不退款、拖延退款。→ S1
- why: 主管機關的立場是：應記載事項第 5 點要求契約成立後確實履行，業者不得任意以標價錯誤不履行；是否構成權利濫用或違反誠信，由法院依個案判斷（EC-14）。「保留取消權」的寫法也可能落入不得記載第 4 點。
- law: EC-07 · EC-14
- state: template · source: ecommerce-tw@0.1.0 · approved_by: — · date: —

### CON-DEL-01 · 交付方式與出貨時間
- dimension: SLA
- position: 列出可選的配送方式（宅配、超商取貨、門市自取）與各自的預估出貨天數；預購商品在商品頁與結帳頁都寫明預計出貨日。
- fallback: 預購延遲時主動通知，讓消費者選擇等待或取消並全額退款。
- walk_away: 預購期超過 [填寫：30] 天而未經 S1 核准；或延遲時不給取消權。
- why: 交付方式是應記載事項第 7 點；預購拉長，等於用消費者的錢週轉，延遲一多就成為集體客訴。
- law: EC-07
- state: template · source: ecommerce-tw@0.1.0 · approved_by: — · date: —

### CON-FEE-01 · 運費
- dimension: PAY
- position: 寫明運費金額、免運門檻、誰負擔；退貨運費由我方負擔。
- fallback: —
- walk_away: 沒寫運費卻向消費者收；或消費者行使七日解除權時要消費者付退貨運費。
- why: 沒寫的運費由企業負擔（應記載 9）；七日解除權「無須負擔任何費用」（消保法第 19 條）。
- law: EC-07 · EC-02
- state: template · source: ecommerce-tw@0.1.0 · approved_by: — · date: —

### CON-RET-01 · 七日解除權
- dimension: REF
- position: 消費者收到商品後 7 日內，可以退回商品或書面通知解除契約，無須說明理由、無須負擔費用。我方收到書面通知後 15 日內取回商品；收到商品後 15 日內退款至原付款方式。為了檢查所必要的拆封、試穿，不影響退貨。
- fallback: 延長為 [填寫：例如 14] 天鑑賞期，作為行銷賣點。
- walk_away: 「拆封不退」「特價品不退」「退貨收手續費」「只能換貨不能退款」「需附完整原包裝才受理」作為一般規則。
- why: 消保法第 19 條是強制規定；條款限制它無效，也違反不得記載第 5 點。「7 天」是猶豫期，不是試用期，但消費者為了確認商品而必要的檢查不會讓解除權消滅（EC-05）。
- law: EC-02 · EC-03 · EC-05 · EC-07
- state: template · source: ecommerce-tw@0.1.0 · approved_by: — · date: —

### CON-EXC-01 · 不適用七日解除權的商品
- dimension: REF
- position: 只就「通訊交易解除權合理例外情事適用準則」列的七類主張例外，而且**在消費者下單前**於商品頁清楚告知。電商最常用的三類：易腐敗或保存期限短的商品、依消費者要求客製化的商品、已拆封的個人衛生用品。
- fallback: —
- walk_away: 把整個品類或整檔活動宣告為不適用；或只寫在條款頁深處、商品頁沒告知。
- why: 準則第 2 條的例外須「經企業經營者告知消費者」才能排除解除權；沒告知或不屬於七類，就照樣可以退。
- law: EC-04
- state: template · source: ecommerce-tw@0.1.0 · approved_by: — · date: —

### CON-CHG-01 · 單方變更
- dimension: CHG
- position: 已成立的訂單不變更商品規格、產地、配件；條款修改只對修改後的新訂單生效，並在網站公告。
- fallback: 缺貨需替代品時，先取得消費者同意，不同意即全額退款。
- walk_away: 「本公司得隨時修改商品內容或條款，消費者不得異議」。
- why: 不得記載第 3 點。
- law: EC-07
- state: template · source: ecommerce-tw@0.1.0 · approved_by: — · date: —

### CON-ADV-01 · 商品頁與廣告內容
- dimension: COMP
- position: 商品頁的名稱、價格、規格、圖片視為契約內容；商品圖與實物有差異之處（顏色、尺寸）以文字說明。
- fallback: —
- walk_away: 「圖片僅供參考」「以實物為準」作為免責文字。
- why: 網頁資訊是契約內容（應記載 3），廣告不得寫僅供參考（不得記載 6），企業對消費者的義務不得低於廣告內容（消保法第 22 條）。
- law: EC-07 · EC-10
- state: template · source: ecommerce-tw@0.1.0 · approved_by: — · date: —

### CON-PAY-01 · 付款方式與分期
- dimension: PAY
- position: 列出付款方式；提供分期或先買後付時，寫明由哪一家業者提供、利率或手續費、逾期效果。
- fallback: —
- walk_away: 把先買後付的債權人寫成我方、或不揭露利息與費用。
- why: 應記載第 8 點要求主動揭露信用交易的當事人與費用。
- law: EC-07
- state: template · source: ecommerce-tw@0.1.0 · approved_by: — · date: —

### CON-ACC-01 · 帳號安全與冒用
- dimension: COMP
- position: 知悉帳號被冒用時立即暫停交易與使用；維持合理的系統安全措施。
- fallback: —
- walk_away: 「帳號遭盜用之損失由會員自行負擔」一律免責。
- why: 應記載第 12、13 點。
- law: EC-07
- state: template · source: ecommerce-tw@0.1.0 · approved_by: — · date: —

### CON-SUB-01 · 訂閱與自動續約會員
- dimension: TERM
- position: 自動續約另設**單獨勾選**，不預設勾選；結帳前清楚顯示續約週期、扣款金額、扣款日、取消方式；每期扣款前通知；取消和加入一樣容易。
- fallback: 首期優惠價到期後的價格，在加入時就顯示。
- walk_away: 預設同意自動續約或預設不通知扣款；取消要打電話或寄紙本。→ S1
- why: 主管機關正在修正網路交易應記載事項，擬禁止預設同意自動續約扣款、要求單獨勾選與易進易出（EC-08）。新規定生效前就照做，改版成本最低。
- law: EC-08 · EC-06
- state: template · source: ecommerce-tw@0.1.0 · approved_by: — · date: —

### CON-GIFT-01 · 禮券、電子票券、儲值金
- dimension: REF
- position: 發行前由執行長與法務窗口核准（S1），並先確認是否適用「零售業等商品（服務）禮券定型化契約應記載及不得記載事項」及其履約保證要求（銀行保證、信託等）。
- fallback: 只發行贈送型、無償取得的折價券（不是禮券），寫明使用條件與期限。
- walk_away: 收了錢的禮券沒有履約保證；或對付費禮券設使用期限而未確認公告是否允許。
- why: 付費禮券是預收款，公司倒閉時消費者求償無門，所以公告要求履約保證；儲值金若可轉讓或提領，還可能觸及電子支付的監理（EC-15、EC-17）。
- law: EC-15 · EC-17
- state: template · source: ecommerce-tw@0.1.0 · approved_by: — · date: —

### CON-PTS-01 · 會員點數
- dimension: PRICE
- position: 寫明點數取得方式、折抵比例、有效期限、退貨時點數如何扣回；點數規則修改提前 [填寫：30] 天公告，修改前已取得的點數依原規則。
- fallback: —
- walk_away: 「本公司得隨時調整或取消點數，不另通知」。
- why: 點數沒有專門公告，但條款仍受消保法第 12 條「違反誠信、顯失公平者無效」的檢驗（EC-06）；可兌換現金的點數另觸發 S1。
- law: EC-06
- state: template · source: ecommerce-tw@0.1.0 · approved_by: — · date: —

### CON-DSP-01 · 客訴與爭議處理
- dimension: LAW
- position: 寫明客服管道與處理時間；消費者申訴在 15 日內妥適處理；保存訂單、對話與物流紀錄，但不以我方紀錄作為唯一證據。
- fallback: —
- walk_away: 「一切以本公司系統紀錄為準」。
- why: 應記載第 14 點、不得記載第 7 點；消保法要求企業對申訴於 15 日內妥適處理（EC-12）。
- law: EC-07 · EC-12
- state: template · source: ecommerce-tw@0.1.0 · approved_by: — · date: —

### CON-LAW-01 · 準據法與管轄
- dimension: LAW
- position: 中華民國法律；以 [填寫：公司所在地] 地方法院為第一審管轄法院，但不排除消保法第 47 條（消費關係發生地法院）與小額訴訟程序的管轄。
- fallback: —
- walk_away: 只約定我方所在地法院且排除其他法定管轄；或約定外國法。
- why: 不得記載第 8 點。
- law: EC-07 · EC-11
- state: template · source: ecommerce-tw@0.1.0 · approved_by: — · date: —

---

## 上線前五分鐘自我檢查

- [ ] 結帳頁有確認步驟，顯示總額與運費
- [ ] 條款裡沒有「最終解釋權」「僅供參考」「拆封不退」「特價品不退」「以本公司紀錄為準」
- [ ] 不適用七日解除權的商品，在商品頁就告知，而且屬於準則七類
- [ ] 自動續約是單獨勾選、沒有預設打勾
- [ ] 客服電話、電子郵件、地址都在
