---
file: playbook/oem-odm-sell
contract_type: OEM／ODM 代工合約（含開發、模具）
posture: sell
decision_type: sell.oem_odm
pack: manufacturing-tw@0.1.0
language: zh-TW
written_by: Claude（AI）
---

# Playbook：OEM／ODM 代工（賣方）

**什麼時候用：** 品牌客戶委託你生產掛他們品牌的產品。OEM 是客戶給設計、你照做；ODM 是你設計、客戶掛牌。

**第一件事，分清楚是 OEM 還是 ODM。** 兩者的風險方向相反：

| | OEM（客戶設計） | ODM（我方設計） |
|---|---|---|
| 設計瑕疵誰負責 | 客戶 | 我方 |
| 設計成果歸誰 | 客戶 | 應該是我方，客戶取得使用權 |
| 最大風險 | 被要求為客戶的設計背書 | 把自己的設計和製程送給客戶 |

很多合約混著寫，結果是 ODM 的責任配上 OEM 的權利。這份 playbook 每一列都會分開寫。

**所有列都是 `state: template`。**

---

### OEM-IP-01 · 開發成果與製程 know-how
- dimension: 智財（IP）
- position: 客戶提供的設計、圖面、商標歸客戶；我方的製程、治具設計、檢驗方法、生產 know-how 及開發過程中產生的**通用**改良歸我方。ODM 的產品設計歸我方，客戶取得在合約期間內、該產品上的非專屬使用權。
- fallback: ODM 中**專為客戶開發**的外觀與專屬功能設計歸客戶，但我方保留通用技術與製程；客戶付清開發費後才移轉。
- walk_away: 「開發過程中產生之一切智慧財產權及改良均歸甲方所有」，且涵蓋製程。→ R2
- why: 沒有約定時，受託開發的專利申請權屬於發明人一方，出資人只能實施（專利法 §7 III）；著作則以受聘人為著作人、著作財產權歸受聘人，出資人得利用（著作權法 §12）。**預設對你有利，所以客戶一定會想改。** 改到製程，就是把你吃飯的本事送出去。
- law: TW-08 · TW-329
- state: template · source: manufacturing-tw@0.1.0 · approved_by: — · date: —

### OEM-IP-02 · 生產移轉與文件交付
- dimension: IP · TERM
- position: 合約終止時，我方交還客戶提供的圖面與客戶所有的模具；不負責將生產移轉到其他工廠，不交付作業標準書與製程參數。
- fallback: 有償協助移轉，費用另議；只交付客戶產品規格層級的文件，不含我方製程。
- walk_away: 無償交付完整製程文件、原物料來源清單，並協助客戶在其他工廠量產。→ R2
- why: 這條讓客戶可以隨時把你的生產能力帶走、換一家更便宜的工廠。
- law: TW-28
- state: template · source: manufacturing-tw@0.1.0 · approved_by: — · date: —

### OEM-IP-03 · 模具歸屬與留置
- dimension: IP · PAY
- position: 模具費由客戶**全額付清**後，模具所有權歸客戶，由我方無償保管至合約終止後 [填寫：6] 個月；保管期間的正常損耗、模具壽命屆滿的更新費用由客戶負擔。客戶有未付款項時，我方得留置模具。
- fallback: 模具費分攤於單價時，以累計出貨量達 [填寫：數量] 時視為付清；未付清前所有權歸我方。
- walk_away: 模具歸客戶但費用未付清、我方仍負保管與維修責任、不得留置，且客戶可隨時取回。
- why: 模具常常是一張單裡最貴的資產。民法 §928 讓占有他人動產、且債權與該動產有牽連關係的債權人，於債權到期未受清償時可以留置；客戶合約常寫「乙方拋棄留置權」，這一句要刪掉或附條件。
- law: TW-325
- state: template · source: manufacturing-tw@0.1.0 · approved_by: — · date: —

### OEM-LIA-01 · 產品責任與保險
- dimension: 責任與補償（LIA）· 合規（COMP）
- position: 設計瑕疵、標示與警告、行銷宣稱所生的責任由客戶負擔（OEM 全部設計、ODM 中客戶指定的部分）；製造瑕疵由我方負擔，以 CPO-LIA-01 的上限為限。雙方各自投保產品責任險，保額 [填寫：新台幣 ____]，客戶列我方為附加被保險人。
- fallback: 製造瑕疵造成的人身傷害責任不設上限，但其他損害仍有上限；我方投保並將客戶列為附加被保險人。
- walk_away: 不論設計或製造，一切產品責任與召回費用由我方負擔，沒有上限。→ R1、S2
- why: 消費者保護法 §7 對設計、生產、製造商品的企業經營者課以責任，原則上不以過失為要件，而且是連帶；這對消費者是推不掉的（TW-330）。合約只能決定**雙方內部怎麼分攤**，所以分攤要依「誰造成的」。
- law: TW-330 · TW-01
- state: template · source: manufacturing-tw@0.1.0 · approved_by: — · date: —

### OEM-ETH-01 · 獨家與競業
- dimension: 道德與限制（ETH）· 終止（TERM）
- position: 不接受獨家或競業。我方不得以客戶商標或客戶專屬設計為他人生產。
- fallback: 只限客戶**專屬設計**的產品，期間不超過合約期間加 6 個月，且客戶每年採購量達 [填寫：金額] 才有效。
- walk_away: 不得為任何第三人生產「同類或類似產品」，沒有期間或地域限制，也沒有對應的採購承諾。→ R3
- why: 中小工廠的生存在於產能可以賣給很多家。用不確定的「類似產品」綁住產線，等於把整間工廠的命運交給一個客戶。
- law: TW-337
- state: template · source: manufacturing-tw@0.1.0 · approved_by: — · date: —

### OEM-PRICE-01 · 年降
- dimension: 調價（PRICE）
- position: 不約定固定年降；每年依實際成本與量檢討單價。
- fallback: 年降以 [填寫：2]% 為上限、最多 [填寫：3] 年，且以客戶年度採購量達 [填寫：數量] 為條件；原物料調價條款（CPO-PRICE-01）優先適用。
- walk_away: 每年降價 5% 以上、沒有年限，且原物料上漲時不得調價。→ R3
- why: 年降是車用與電子業常見條款。沒有條件的年降，加上原物料上漲，三年後這個產品就是賠錢在做。
- law: TW-27
- state: template · source: manufacturing-tw@0.1.0 · approved_by: — · date: —

### OEM-PUB-01 · 商標與品牌使用
- dimension: 公開宣傳（PUB）
- position: 我方只依客戶指示在產品與包裝上使用客戶商標；客戶擔保其商標與設計不侵害第三人權利，並負責處理侵權主張。
- fallback: 雙方就各自提供的部分互相擔保。
- walk_away: 我方要擔保客戶的商標與設計不侵權。
- why: 掛誰的牌，誰就要確保牌子沒問題。
- law: —
- state: template · source: manufacturing-tw@0.1.0 · approved_by: — · date: —

### OEM-SLA-01 · 開發階段的里程碑與費用
- dimension: SLA · PAY
- position: 開發分階段（設計、打樣、試產、量產），每階段由客戶書面確認後才進入下一階段；開發費依階段付款，不以「量產成功」為唯一付款條件。
- fallback: 開發費的 [填寫：50]% 於簽約時付，餘款於試產確認時付；量產不成不退已付款項。
- walk_away: 開發費全部以量產或客戶最終驗收為條件，且客戶可以不附理由不驗收。
- why: 開發是承攬性質的工作（民法 §490），報酬原則上於工作完成時給付（民法 §505）；沒有分階段，客戶可以用「不驗收」無限期不付錢。
- law: TW-320 · TW-321
- state: template · source: manufacturing-tw@0.1.0 · approved_by: — · date: —

### OEM-COMP-01 · 出口管制與終端用途
- dimension: 合規（COMP）
- position: 客戶負責確認產品的終端用途與目的地符合出口管制；我方得要求客戶提供終端用途聲明，發現疑慮時得暫停出貨，不負遲延責任。
- fallback: 雙方各自就自己的出口行為負責。
- walk_away: 我方要擔保整個供應鏈與終端用途符合各國管制，且沒有暫停權。→ R4、E7
- why: 戰略性高科技貨品非經許可不得輸出，且應據實申報用途及最終使用人（貿易法 §13）；違反的後果無法用合約補救。
- law: TW-335
- state: template · source: manufacturing-tw@0.1.0 · approved_by: — · date: —

---

*本檔由 AI 撰寫，不是法律意見。立場是建議起點，必須由公司有權限的人核准後才算數。*
