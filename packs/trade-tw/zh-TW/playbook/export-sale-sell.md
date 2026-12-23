---
file: playbook/export-sale-sell
contract_type: 出口與國內銷售（報價單、形式發票、銷售確認書、一般交易條件、買方採購單）
posture: sell
decision_type: sell.export.our_terms / sell.export.negotiated / sell.domestic
pack: trade-tw@0.1.0
language: zh-TW
---

# Playbook：出口與國內銷售（賣方）

**最常見的錯，不是條款寫錯，是根本沒有條款。** 多數貿易商的「合約」是一張形式發票（PI）加幾封電子郵件。所以這份 playbook 的第一件事，是讓你的一般交易條件**真的成為合約的一部分**。

**審閱時，每一列都先看 `mirror`：我們答應買方的，供應商有沒有答應我們。**

**所有列都是 `state: template`。**

---

### EXP-FORM-01 · 合約怎麼成立、誰的條款算數
- dimension: LAW
- position: 每一張報價單、PI、銷售確認書都印上「本交易適用賣方一般交易條件（附件或網址），買方下單即表示接受；買方採購單上的其他條款，除經賣方書面同意外，不適用」。新客戶第一筆交易，取得對方簽回的一般交易條件。
- fallback: 買方堅持用其 PO 條款時，送 `sell.export.negotiated` 逐條比對，在 PI 上列出「以下條款不適用」的清單。
- walk_away: 對方 PO 條款與我方條件互相衝突，而雙方都沒有書面處理，就出貨。
- mirror: IMP-FORM-01
- why: 承諾附加、限制或變更，視為拒絕原要約而為新要約（民法 §160 II；CISG §19 也採類似規則）。來回寄 PO 和 PI，最後出貨那一刻，可能是對方的條款成立。
- law: TW-23 · TW-100 · TW-116
- state: template · source: trade-tw@0.1.0 · approved_by: — · date: —

### EXP-INCO-01 · 貿易條件（Incoterms®）
- dimension: SLA
- position: FCA（貨櫃）或 FOB（散裝），寫明 Incoterms® 2020 版與具體地點，例如「FCA Taichung Port, Incoterms® 2020」。
- fallback: CIF／CIP 到目的港；投保責任由我方負擔，保額為發票金額 110%。
- walk_away: DDP 到我方沒有進口商身分、不熟悉關稅與法規的國家；或 DDP 到受制裁或管制地區（S1）。
- mirror: IMP-INCO-01
- why: Incoterms 決定風險何時移轉、誰付運費與保險、誰負責通關。DDP 代表我方要當進口國的進口人，要付當地關稅；關稅一變，利潤就沒了。注意：Incoterms 不處理所有權何時移轉，也不處理付款。
- law: TW-118 · TW-103
- state: template · source: trade-tw@0.1.0 · approved_by: — · date: —

### EXP-TITLE-01 · 所有權保留
- dimension: PAY
- position: 貨款全部付清前，所有權仍屬賣方。
- fallback: 記帳交易才堅持；信用狀或預付交易可以放棄。
- walk_away: —
- mirror: —
- why: 買方倒閉時，所有權保留可能讓我們取回貨物。但效力依貨物所在地的法律決定，很多國家需要登記，不要把它當成唯一的保障。
- law: TW-103
- state: template · source: trade-tw@0.1.0 · approved_by: — · date: —

### EXP-PAY-01 · 付款條件
- dimension: PAY
- position: 依 `payment-lc.md` 的付款階梯：新客戶預付或即期信用狀；老客戶依核准的放帳額度。
- fallback: 見 `payment-lc.md` 的 PAY-TERM-01。
- walk_away: 超過放帳額度出貨，或在收款前交出正本提單（S2）。
- mirror: PAY-TERM-01
- why: 貿易公司最大的損失通常是收不到錢，不是條款。
- law: TW-25
- state: template · source: trade-tw@0.1.0 · approved_by: — · date: —

### EXP-INSP-01 · 買方的檢驗與通知期
- dimension: SLA
- position: 買方應於貨物到達目的地後 [填寫：14] 日內檢驗，發現數量或外觀瑕疵於 [填寫：7] 日內以書面通知並附公證報告或照片；隱藏瑕疵於發現後 [填寫：7] 日內通知，且最遲不超過交貨後 [填寫：12] 個月。逾期視為接受。
- fallback: 通知期延長到 30 日，最長期限與 EXP-WAR-01 的保固期一致。
- walk_away: 沒有任何通知期，或通知期比 mirror（供應商給我們的）長，而差額沒有人承擔。
- mirror: IMP-INSP-01
- why: 適用 CISG 時，買方在「合理期間」內通知即可，最長可到實際交付後兩年（CISG §39）。適用台灣民法時，買方要從速檢查、即時通知（民法 §356）。這一列決定了我們對買方負責多久，而供應商只對我們負責到 IMP-INSP-01 寫的那一天。
- law: TW-101 · TW-102 · TW-117
- state: template · source: trade-tw@0.1.0 · approved_by: — · date: —

### EXP-WAR-01 · 品質保證與救濟方式
- dimension: SLA
- position: 保證貨物符合雙方書面確認的規格與樣品，期間為出貨後 [填寫：12] 個月。不保證適合特定用途，除非書面約定。救濟方式限於修補、換貨或退還該批貨款，由賣方選擇。
- fallback: 保固期延長，但不超過 mirror 的保固期加 [填寫：3] 個月；超過部分只負責換貨。
- walk_away: 保固期比 mirror 長 6 個月以上，或保證「適合買方用途」，而我方不知道用途。
- mirror: IMP-WAR-01
- why: 「適合特定用途」是貿易商最難控制的承諾，因為我們不是製造商，也通常不知道買方拿去做什麼。
- law: TW-101 · TW-05
- state: template · source: trade-tw@0.1.0 · approved_by: — · date: —

### EXP-LIA-01 · 責任上限與間接損失
- dimension: LIA
- position: 賣方對每筆訂單的總責任，以該筆訂單金額為上限；不負責所失利益、停工損失、對第三人的違約金與商譽損失。但故意或重大過失不在此限。
- fallback: 上限提高到該筆訂單金額的 [填寫：150]%；或以我方產品責任保險的保額為上限。
- walk_away: 沒有上限，或沒有排除間接損失。→ R1
- mirror: IMP-LIA-01
- why: 民法 §216 預設賠償包含所失利益。買方生產線停一天的損失，可能是整筆訂單的好幾倍。上限要明文排除故意或重大過失，否則依民法 §222 那一部分無效，反而讓人質疑整條的效力。
- law: TW-05 · TW-01
- state: template · source: trade-tw@0.1.0 · approved_by: — · date: —

### EXP-LD-01 · 延遲交貨違約金
- dimension: REF
- position: 沒有違約金；延遲超過 [填寫：30] 日，買方可解除該筆未交貨部分並取回已付款項。
- fallback: 每延遲一週 0.5%，上限為該筆訂單金額的 5%，且是延遲的唯一救濟。
- walk_away: 上限超過 10%，或違約金之外還可以請求其他損害賠償。→ R1
- mirror: IMP-LD-01
- why: 我們的交期取決於工廠和船期。答應買方的違約金，要先確認工廠對我們有同樣的承諾。過高的違約金法院可以酌減（民法 §252），但不要把希望寄託在酌減。
- law: TW-04
- state: template · source: trade-tw@0.1.0 · approved_by: — · date: —

### EXP-FM-01 · 不可抗力與暫停履行
- dimension: FM
- position: 不可抗力包括天災、戰爭、疫病、港口封閉、罷工、**政府禁令、出口許可被拒或撤銷、制裁**，以及供應商因前述原因不能交貨。發生時賣方可暫停履行；持續超過 [填寫：60] 日，任一方可解除未履行部分。
- fallback: 刪除「供應商不能交貨」，但保留其他項目。
- walk_away: 不可抗力不包括政府禁令與出口許可，或發生時仍要負延遲責任。
- mirror: IMP-FM-01
- why: 出口許可被拒或新增制裁時，我們在法律上**不能**出貨。沒有這一條，不出貨就是違約。
- law: TW-110 · TW-111
- state: template · source: trade-tw@0.1.0 · approved_by: — · date: —

### EXP-PRICE-01 · 價格、關稅與匯率
- dimension: PRICE
- position: 價格不含進口國的關稅、反傾銷稅、加值稅與其他稅費，由買方負擔。報價有效期 [填寫：30] 日。
- fallback: 從接單到出貨期間，若我方的採購成本因關稅或匯率變動超過 [填寫：5]%，雙方重新議價；談不攏，任一方可取消未出貨部分。
- walk_away: 固定價格長約（超過 6 個月）且我方負擔目的地關稅。
- mirror: IMP-PRICE-01
- why: 2025 年起各國關稅變動頻繁。DDP 或含稅報價，等於我方替買方承擔政策風險。
- law: —
- state: template · source: trade-tw@0.1.0 · approved_by: — · date: —

### EXP-COMP-01 · 出口管制、制裁與最終用途
- dimension: COMP
- position: 買方聲明貨物不會用於大規模毀滅性武器或軍事用途，不會轉售或轉運到受管制或受制裁的國家、組織或個人；同意在賣方要求時提供最終用途保證書；違反時賣方可立即解除契約並不負責任。
- fallback: 只保留「遵守適用的出口管制法令」加上「賣方因法令不能履行時免責」。
- walk_away: 買方拒絕說明最終用途，或拒絕提供最終用途保證書。→ S1、E3
- mirror: —
- why: 依貿易署的說明，不願說明最終用途是最典型的紅旗之一。條款保護不了刑事責任，但能讓我們在發現問題時合法地不出貨。篩檢步驟見 `policies/screening-checklist.md`。
- law: TW-110 · TW-111 · TW-112
- state: template · source: trade-tw@0.1.0 · approved_by: — · date: —

### EXP-LAW-01 · 準據法與 CISG
- dimension: LAW
- position: 適用中華民國法律，並明文排除 CISG 的適用。
- fallback: 接受買方所在國法律。這時 CISG 很可能自動適用，所以**用條款把 CISG 的空白補起來**：明訂檢驗與通知期（EXP-INSP-01）、救濟方式（EXP-WAR-01）、責任上限（EXP-LIA-01）。CISG 允許當事人以約定排除或變更它的規定（CISG §6）。
- walk_away: 準據法是外國法，且同時約定外國法院專屬管轄。→ R4、E6
- mirror: IMP-LAW-01
- why: 台灣不是 CISG 締約國，但當買方在締約國、且爭議在締約國處理時，CISG 仍可能適用在我們的合約上。沒有寫清楚，雙方會為了「適用什麼法」先打一輪。
- law: TW-115 · TW-116 · TW-117 · TW-21
- state: template · source: trade-tw@0.1.0 · approved_by: — · date: —

### EXP-DISP-01 · 爭議解決
- dimension: LAW
- position: 先協商 [填寫：30] 日；不成，交中華民國仲裁協會依其規則在台北仲裁。
- fallback: 新加坡國際仲裁中心或香港國際仲裁中心仲裁；買方在中國大陸時，考慮香港。小額爭議（低於 [填寫：USD 50,000]）約定由一位仲裁人以書面審理。
- walk_away: 買方所在國法院專屬管轄，而我方是可能要追錢的一方。→ R4、E6
- mirror: IMP-DISP-01
- why: 我方是賣方，最可能的爭議是追貨款，所以要選**判斷能在買方財產所在地執行**的方式。貿易法 §26 也要求出進口人以仲裁、調解或和解處理貿易糾紛；貿易署可以協助聯繫對方，但它不是法院。
- law: TW-113 · TW-21 · TW-119 · TW-120
- state: template · source: trade-tw@0.1.0 · approved_by: — · date: —

### EXP-GOV-01 · 賣給政府機關或國營事業
- dimension: COMP
- position: 對方會用工程會「財物採購契約範本」，通常不能改。我方的工作是在投標前比對：範本比我方條件多了哪些義務（逾期違約金、保固金、驗收程序、履約保證金），並確認供應商撐得住。
- fallback: —
- walk_away: 投標前沒有比對，就送出投標文件。→ R5
- mirror: —
- why: 投標即視為接受招標文件，得標後才發現條件撐不住，退出的代價很高。
- law: TW-35
- state: template · source: trade-tw@0.1.0 · approved_by: — · date: —

> **跨法域替換：** 在非台灣法下，以 CISG 或買方國家的買賣法替換民法 §354 以下的瑕疵擔保；美國州法下注意 UCC §2-207（條款戰爭）與 §2-719（限制救濟方式）。

---

## 最低標準：業務可以自己簽的銷售

全部符合時，是 `sell.export.our_terms`，業務主管依金額權限核准：
- 使用我方 PI 或銷售確認書，附我方一般交易條件，**一字未改**；
- 貿易條件是 FCA、FOB、CFR、CIF、CPT 或 CIP；
- 付款方式在核准的放帳額度內，或是預付或即期信用狀；
- 篩檢清單全部通過，沒有紅旗；
- 買方沒有另附任何條款。

任何一項不符，送法務窗口。

---

*本檔由 AI 撰寫，不構成法律意見。*
