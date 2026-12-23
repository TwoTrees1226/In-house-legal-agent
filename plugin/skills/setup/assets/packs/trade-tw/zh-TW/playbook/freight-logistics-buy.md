---
file: playbook/freight-logistics-buy
contract_type: 承攬運送、報關、倉儲、運輸保險
posture: buy
decision_type: buy.logistics
pack: trade-tw@0.1.0
language: zh-TW
---

# Playbook：物流、報關與保險（委託方）

物流合約大多是對方的格式條款，改不了。**重點不是改條款，是知道責任上限有多低，然後用保險補足。** 貨物在海上滅失，運送人依法通常只賠每件 666.67 SDR 或每公斤 2 SDR（取其高）；一個貨櫃的電子零件，可能只賠到貨值的一小部分。

**所有列都是 `state: template`。**

---

### LOG-LIM-01 · 責任上限
- dimension: LIA
- position: 接受法定或公約的責任上限，但**每一批貨都用 LOG-INS-01 的貨物保險補足**；高價值貨物在提單或託運單上申報價值。
- fallback: —
- walk_away: 貨物沒有保險，又接受運送人或承攬業者的責任上限，而貨值超過 [填寫：金額]。
- mirror: —
- why: 海商法 §70 II：運送人對貨物滅失或毀損的責任，每件不超過 666.67 SDR 或每公斤 2 SDR，以較高者為限，除非託運人在裝載前已聲明性質與價值並記載於載貨證券。承攬運送人的責任，民法 §661 以下另有規定。上限改不了，能做的是保險。
- law: TW-126 · TW-127
- state: template · source: trade-tw@0.1.0 · approved_by: — · date: —

### LOG-INS-01 · 貨物運輸保險
- dimension: LIA
- position: 由**承擔風險的那一方**投保；我方承擔運輸風險時（例如 FCA、FOB、EXW 進口，或 CIF、CIP 出口），投保 ICC (A) 或同等條款，保額為發票金額的 110%，含罷工、戰爭險；保單受益人寫清楚。
- fallback: 低價值貨物投保 ICC (C)。
- walk_away: 依貿易條件我方承擔風險，卻沒有人投保。
- mirror: EXP-INCO-01 · IMP-INCO-01
- why: 貿易條件決定風險何時移轉；風險在誰身上，就是誰的損失。Incoterms 2020 下，CIF 只要求賣方投保 ICC (C)，CIP 要求 ICC (A)；買方想要更多保障，要另外約定。
- law: TW-118 · TW-129
- state: template · source: trade-tw@0.1.0 · approved_by: — · date: —

### LOG-NOTICE-01 · 貨損通知期限
- dimension: SLA
- position: 收貨時發現外觀損害，在交貨單上**當場註記**；看不出來的損害，在收貨後**三日內**書面通知運送人；同時通知保險公司與公證行。把這兩個期限寫進收貨流程。
- fallback: —
- walk_away: —
- mirror: IMP-INSP-01
- why: 海商法 §56：收貨時沒有書面通知，推定貨物依載貨證券的記載交清；毀損不顯著的，應於提貨後三日內通知；而貨物受領之日起一年內不起訴，運送人的責任消滅。承攬運送也有一年的短期時效（民法 §666）。錯過這些期限，保險公司代位求償也會受影響。
- law: TW-126 · TW-127
- state: template · source: trade-tw@0.1.0 · approved_by: — · date: —

### LOG-LIEN-01 · 留置權與欠款
- dimension: PAY
- position: 承攬業者的留置權只限於**該批貨物**的運費與費用；不得因我方其他批次的欠款留置本批貨物。
- fallback: 接受一般留置權，但我方準時付款，並保留每批費用的對帳紀錄。
- walk_away: —
- mirror: —
- why: 承攬運送人就運送物有留置權（民法 §662）；格式條款常把它擴大到所有欠款，一次爭議就能卡住所有貨。
- law: TW-127
- state: template · source: trade-tw@0.1.0 · approved_by: — · date: —

### LOG-BROKER-01 · 報關與申報正確性
- dimension: COMP
- position: 報關行依我方提供的資料申報；**稅則號列、原產地、貨物價值由我方確認後才申報**；報關行發現資料可能不正確時，要在申報前通知我方。我方保留每一份報單與委任書。
- fallback: —
- walk_away: 報關行可以自行決定稅則或原產地，而我方事後才知道。
- mirror: —
- why: 報關錯誤的罰則落在貨主身上，報關行的委任不會讓我們免責。出口戰略性高科技貨品時，報單上的輸出許可號碼尤其重要。
- law: TW-110 · TW-114
- state: template · source: trade-tw@0.1.0 · approved_by: — · date: —

### LOG-RELEASE-01 · 放貨與正本提單
- dimension: PAY
- position: 出口時，承攬業者**只能憑我方書面放貨指示**放貨給買方（電放、正本提單或海運單）；收到貨款前不發電放、不交正本提單。
- fallback: —
- walk_away: 承攬業者由買方指定，又不接受我方的放貨指示。
- mirror: PAY-TERM-01
- why: 對賣方來說，提單是最後一道保障。貨被放走而錢沒收到，是貿易商最常見的大額損失之一。FOB 出口時，承攬業者常是買方指定的，要特別小心。
- law: TW-25 · TW-126
- state: template · source: trade-tw@0.1.0 · approved_by: — · date: —

### LOG-WH-01 · 倉儲
- dimension: LIA
- position: 倉儲業者對保管期間的滅失、毀損負責；倉庫要投保火險；盤點差異超過 [填寫：0.5]% 時，倉儲業者負責。
- fallback: 責任以每公斤或每件的約定金額為上限，我方自行投保存貨險。
- walk_away: 倉儲業者對任何滅失都不負責，而我方沒有存貨保險。
- mirror: —
- why: 倉庫是存貨最集中的地方，責任上限加保險要算清楚。
- law: TW-128
- state: template · source: trade-tw@0.1.0 · approved_by: — · date: —

### LOG-SAN-01 · 船舶、航線與制裁
- dimension: COMP
- position: 承攬業者不得使用受制裁的船舶、船東或經由受制裁的港口轉運；有疑問時先告知我方。
- fallback: —
- walk_away: —
- mirror: EXP-COMP-01
- why: 貨經過受制裁的港口或船舶，銀行可能拒絕處理相關的信用狀或匯款。
- law: TW-111 · TW-112
- state: template · source: trade-tw@0.1.0 · approved_by: — · date: —

---

*本檔由 AI 撰寫，不構成法律意見。*
