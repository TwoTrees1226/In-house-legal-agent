---
file: playbook/import-purchase-buy
contract_type: 進口與國內採購（我方採購單、一般採購條件、供應商的銷售條件）
posture: buy
decision_type: buy.purchase.our_terms / buy.purchase.negotiated
pack: trade-tw@0.1.0
language: zh-TW
---

# Playbook：進口與國內採購（買方）

這份是 `export-sale-sell.md` 的鏡子。**採購合約的立場，要撐得起銷售合約的承諾。** 先問：這批貨最後賣給誰、我們答應了對方什麼？再回頭看供應商給了我們什麼。

進口商還有一個額外身分：**在台灣法上，你就是製造商**（消保法 §9；民法 §191-1 IV）。

**所有列都是 `state: template`。**

---

### IMP-FORM-01 · 誰的條款算數
- dimension: LAW
- position: 每張採購單印上「本採購適用買方一般採購條件；供應商的報價單、PI 或發票上的其他條款，除經買方書面同意外，不適用」。新供應商第一筆交易，取得簽回的一般採購條件。
- fallback: 供應商堅持用其銷售條件時，送 `buy.purchase.negotiated`，特別比對 IMP-INSP-01、IMP-WAR-01、IMP-LIA-01 三列。
- walk_away: 供應商的 PI 寫「買方付款即視為接受本條件」，而我們沒看就付了訂金。
- mirror: EXP-FORM-01
- why: 和銷售端同一個陷阱，方向相反。付訂金常常就是「接受」的動作。
- law: TW-23 · TW-100 · TW-116
- state: template · source: trade-tw@0.1.0 · approved_by: — · date: —

### IMP-INCO-01 · 貿易條件
- dimension: SLA
- position: 和我方銷售端的貿易條件**對齊**：如果我們賣 FOB 台灣港，就買 FOB 或 FCA 起運港，並自己安排運輸與保險，讓風險在我方能控制的地方移轉。
- fallback: CIF／CIP 到台灣港，由供應商投保，但要求保單以我方為被保險人或可背書轉讓，保額 110%。
- walk_away: 我們賣 DDP 或 DAP，卻買 EXW，中間的運輸、通關、風險全部在我們身上，而報價沒有算進去。
- mirror: EXP-INCO-01
- why: 買賣兩端的貿易條件不一致，中間那一段就是我方自己的曝險。這是三角貿易最常算錯的地方。
- law: TW-118 · TW-103
- state: template · source: trade-tw@0.1.0 · approved_by: — · date: —

### IMP-INSP-01 · 我方的檢驗與通知期
- dimension: SLA
- position: 數量與外觀瑕疵：到貨後 [填寫：30] 日內通知；隱藏瑕疵：發現後 [填寫：14] 日內通知，最遲到貨後 [填寫：24] 個月。**通知期至少要和 EXP-INSP-01 一樣長，再加上我方轉手的時間。**
- fallback: 隱藏瑕疵的最長期限與 IMP-WAR-01 的保固期一致。
- walk_away: 供應商條款寫「出貨前檢驗合格即視為最終驗收」，而我們對買方承諾的是到貨後檢驗。
- mirror: EXP-INSP-01
- why: 適用台灣民法時，我方必須從速檢查、即時通知，否則視為承認（民法 §356）；解除或減價權在通知後六個月消滅（民法 §365）。我們的買方卻可能有兩年（CISG §39）。不寫清楚，我們就是夾心。
- law: TW-101 · TW-102 · TW-117
- state: template · source: trade-tw@0.1.0 · approved_by: — · date: —

### IMP-WAR-01 · 供應商的品質保證
- dimension: SLA
- position: 保證符合規格、經雙方簽認的樣品，以及進口地的強制性法規與標準；期間為到貨後 [填寫：24] 個月。救濟方式包括換貨、退款，以及賠償我方因此對下游負擔的合理費用。
- fallback: 期間不短於 EXP-WAR-01 加上 [填寫：3] 個月的轉手時間。
- walk_away: 只保證「出廠時符合規格」，期間短於我方給買方的保固。
- mirror: EXP-WAR-01
- why: 我們給下游的保固，扣掉供應商給我們的保固，差額就是公司自己的錢。
- law: TW-101 · TW-05
- state: template · source: trade-tw@0.1.0 · approved_by: — · date: —

### IMP-LIA-01 · 供應商的責任上限
- dimension: LIA
- position: 不設上限；或上限至少為該筆訂單金額的 [填寫：200]%，且產品責任、侵害智慧財產權、違反法規不受上限限制。
- fallback: 上限為訂單金額，產品責任另以供應商的產品責任保險為上限（取得保單影本，被保險人加列我方）。
- walk_away: 上限低於我方給下游的上限（EXP-LIA-01），而差額沒有保險。
- mirror: EXP-LIA-01
- why: 這是 EXP-LIA-01 的另一面：我們向下游限制責任，向上游盡量不限制。
- law: TW-05 · TW-01
- state: template · source: trade-tw@0.1.0 · approved_by: — · date: —

### IMP-PL-01 · 產品責任、保險與召回
- dimension: LIA
- position: 供應商補償我方因產品瑕疵對消費者或第三人負擔的賠償與召回費用；供應商投保產品責任險，保額 [填寫：USD ____]，我方為附加被保險人。我方自己也投保產品責任險。
- fallback: 只取得補償承諾，由我方投保。
- walk_away: 進口會直接賣給消費者的商品，而我方與供應商都沒有產品責任保險。→ R1
- mirror: OEM-RECALL-01
- why: 輸入商品的企業經營者，視為該商品的設計、生產、製造者，負無過失責任（消保法 §7、§9）；商品有危害消費者安全的事實時，應即回收（消保法 §10）。國外供應商的補償承諾很難執行，保險才是真的。
- law: TW-104 · TW-105 · TW-106
- state: template · source: trade-tw@0.1.0 · approved_by: — · date: —

### IMP-CON-01 · 直接賣給消費者的進口商品
- dimension: COMP
- position: 確認供應商的保固與零件供應，撐得起我們對消費者的保固與退換貨承諾。家電類商品，以「電器買賣定型化契約範本」的保固與維修內容當作消費者端的期待底線。
- fallback: —
- walk_away: 我們對消費者承諾保固與維修，供應商卻不提供零件或技術資料。
- mirror: —
- why: 消費者端的條款受消保法管制，不能用定型化條款排除。上游條款要撐得起下游的法定責任。
- law: TW-104 · TW-02
- state: template · source: trade-tw@0.1.0 · approved_by: — · date: —

### IMP-COMP-01 · 進口合規：檢驗、標示、原產地
- dimension: COMP
- position: 供應商保證貨物符合台灣進口與販售的強制規定，並在出貨前提供所需文件：檢驗報告、成分表、原產地證明、標示所需資料。文件錯誤造成的罰鍰、退運、銷毀費用由供應商負擔。
- fallback: 供應商只負責提供文件；合規判斷由我方負責。
- walk_away: 屬於應施檢驗商品、食品、化粧品、醫療器材等需要許可或查驗的貨物，而我們不知道誰負責申請。→ R5
- mirror: —
- why: 在台灣，進口人是面對海關與主管機關的人。原產地申報錯誤可能涉及反傾銷稅或特定國家的進口限制。
- law: TW-107 · TW-114
- state: template · source: trade-tw@0.1.0 · approved_by: — · date: —

### IMP-IP-01 · 侵害智慧財產權的擔保
- dimension: IP
- position: 供應商保證貨物、包裝與標示不侵害任何第三人的專利、商標、著作權；我方因此被追訴時，供應商負責抗辯與賠償。
- fallback: 只保證在台灣與 [填寫：主要銷售地區] 不侵權。
- walk_away: 依我方提供的規格生產時，供應商要求我方完全負責，而規格其實是供應商提出的。
- mirror: —
- why: 進口商販售侵權商品，可能直接被權利人在台灣追訴；被控侵權時符合 E5。
- law: TW-108
- state: template · source: trade-tw@0.1.0 · approved_by: — · date: —

### IMP-LD-01 · 延遲交貨
- dimension: REF
- position: 每延遲一週，扣訂單金額 [填寫：1]%，上限 10%；延遲超過 [填寫：30] 日，我方可解除並取回訂金。
- fallback: 違約金比例與 EXP-LD-01 一致。
- walk_away: 我方對買方有延遲違約金，供應商對我方沒有。
- mirror: EXP-LD-01
- why: 背對背。
- law: TW-04
- state: template · source: trade-tw@0.1.0 · approved_by: — · date: —

### IMP-FM-01 · 不可抗力
- dimension: FM
- position: 不可抗力事由要明列，不包括供應商自己的原料短缺、勞資爭議、匯率或成本上升。
- fallback: 接受供應商的清單，但要求發生後 [填寫：7] 日內書面通知並提出證明。
- walk_away: 不可抗力包括「成本上升」或「供應商的上游延遲」。
- mirror: EXP-FM-01
- why: 供應商的不可抗力清單越寬，我們對買方的延遲責任就越沒人分擔。
- law: TW-111
- state: template · source: trade-tw@0.1.0 · approved_by: — · date: —

### IMP-PRICE-01 · 價格與匯率
- dimension: PRICE
- position: 價格在訂單確認後固定，不因原料、運費或匯率調整。
- fallback: 價格調整要有公式與指數，並給我方取消未出貨部分的權利。
- walk_away: 供應商可以單方調價，而我們對買方的價格是固定的。
- mirror: EXP-PRICE-01
- why: 背對背：上游浮動、下游固定，風險在我們身上。
- law: —
- state: template · source: trade-tw@0.1.0 · approved_by: — · date: —

### IMP-PAY-01 · 預付與訂金
- dimension: PAY
- position: 新供應商：訂金不超過 [填寫：30]%，尾款見提單副本後支付；或開立信用狀。
- fallback: 預付超過 30% 時，要求銀行履約保證或預付款保證。
- walk_away: 新供應商要求全額預付，金額超過 S2 門檻，沒有任何保證。→ S2
- mirror: PAY-DEP-01
- why: 預付是我方給供應商的放帳。見 `payment-lc.md`。
- law: TW-25
- state: template · source: trade-tw@0.1.0 · approved_by: — · date: —

### IMP-LAW-01 · 準據法
- dimension: LAW
- position: 中華民國法律，排除 CISG；或與 EXP-LAW-01 選同一套法律。
- fallback: 供應商所在國法律，但檢驗通知期、保固期、責任上限以條款明訂（見上方各列）。
- walk_away: 供應商所在國法院專屬管轄。→ R4、E6
- mirror: EXP-LAW-01
- why: 理想狀態是買賣兩端適用同一套法律，至少要讓兩端的期限一樣。
- law: TW-115 · TW-116
- state: template · source: trade-tw@0.1.0 · approved_by: — · date: —

### IMP-DISP-01 · 爭議解決
- dimension: LAW
- position: 中華民國仲裁協會，台北仲裁。
- fallback: 新加坡或香港仲裁；供應商在中國大陸時，考慮香港仲裁。
- walk_away: 供應商所在國法院專屬管轄。→ R4、E6
- mirror: EXP-DISP-01
- why: 我方是買方時，最可能的爭議是品質索賠與退款。要選判斷能在供應商財產所在地執行的地方。
- law: TW-21 · TW-119 · TW-120
- state: template · source: trade-tw@0.1.0 · approved_by: — · date: —

---

*本檔由 AI 撰寫，不構成法律意見。*
