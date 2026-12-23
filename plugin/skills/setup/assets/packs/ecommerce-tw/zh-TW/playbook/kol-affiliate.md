---
file: playbook/kol-affiliate
contract_type: 網紅、業配、直播帶貨、聯盟行銷
posture: buy
decision_type: buy.kol / marketing.affiliate_program
pack: ecommerce-tw@0.1.0
language: zh-TW
public_model: 無契約範本。規範依據為公平交易法第 21 條與公平會對薦證廣告、網路廣告的處理原則（EC-30、EC-31）
written_by: Claude (AI)
---

# Playbook：網紅、業配、直播帶貨、聯盟行銷

電商合約量最大、單價最小、最少人看的一類。風險不在金額，而在**內容**：網紅講出來的話，法律上算我們的廣告。

- 我們是**廣告主**：廣告虛偽不實或引人錯誤，公平會可處新台幣 5 萬到 2,500 萬元罰鍰（公平法第 21 條、第 42 條，EC-30）。
- 網紅是**薦證者**：明知或可得而知仍代言，與我們連帶賠償；不是知名人物或專業人士的，以酬勞十倍為限（EC-30）。
- 網紅自己賣貨、直播帶貨時，網紅本身也可能被當成廣告主。

**每一列都是 `state: template`。**

## 網紅、業配、直播

### KOL-CLAIM-01 · 內容審閱與宣稱
- dimension: COMP
- position: 我方提供可說與不可說的清單；腳本與成品上線前經我方書面確認；網紅不得自行加入功效、療效、比較或數據宣稱。
- fallback: 直播無法事前審閱時，事前給清單並在合約寫明違反清單的責任。
- walk_away: 管制品類（食品、化粧品、保健、醫療器材）的業配不經審閱就上線。→ S2、R5
- why: 錯的那一句話，罰的是我們。
- law: EC-30 · EC-33
- state: template · source: ecommerce-tw@0.1.0 · approved_by: — · date: —

### KOL-DISC-01 · 揭露是廣告
- dimension: COMP
- position: 合約要求網紅以清楚可見的方式標示合作關係（例如「廣告」「合作」「贊助」），標示要在內容開頭或明顯處。
- fallback: —
- walk_away: 要求網紅寫成自發心得、不揭露合作。→ S2
- why: 隱藏對價關係的心得文，可能被認為是引人錯誤的表示（EC-31）。
- law: EC-30 · EC-31
- state: template · source: ecommerce-tw@0.1.0 · approved_by: — · date: —

### KOL-TRUE-01 · 親身使用
- dimension: ETH
- position: 網紅表述的使用經驗須為真實；未實際使用的，不得以使用者身分推薦。
- fallback: —
- walk_away: 提供腳本讓網紅假裝使用。
- why: 薦證廣告的核心就是「真的用過」；造假是最直接的引人錯誤。
- law: EC-30
- state: template · source: ecommerce-tw@0.1.0 · approved_by: — · date: —

### KOL-IP-01 · 內容授權
- dimension: IP
- position: 網紅授權我方在 [填寫：12] 個月內、於我方官網、平台商品頁與廣告投放使用合作內容（含剪輯、加字幕、以網紅帳號投放廣告），不必另付費用。
- fallback: 只授權在官網與社群轉貼；廣告投放另計費用。
- walk_away: 付了費卻只能看、不能用；或我方須永久下架。
- why: 未約定時，著作權原則上歸創作者（著作權法第 12 條，EC-43），付錢不等於拿到使用權。
- law: EC-43
- state: template · source: ecommerce-tw@0.1.0 · approved_by: — · date: —

### KOL-PAY-01 · 付款與交付
- dimension: PAY
- position: 簽約付 [填寫：30]%，內容上線並符合清單後付餘款；未依約上線或內容違反清單，我方可要求修改或下架，並不付餘款。
- fallback: 小額合作上線後一次付清。
- walk_away: 全額預付且沒有修改或退款條件。
- why: 付款時點是唯一的控制工具。
- law: —
- state: template · source: ecommerce-tw@0.1.0 · approved_by: — · date: —

### KOL-TAX-01 · 付款對象與扣繳
- dimension: PAY
- position: 確認付款對象是網紅本人還是經紀公司；付給個人時，依規定扣繳並申報（請會計師確認稅目與費率）。
- fallback: —
- walk_away: 付給個人卻不開立任何憑證或不扣繳。
- why: 漏扣繳的責任在付款的公司。
- law: —
- state: template · source: ecommerce-tw@0.1.0 · approved_by: — · date: —

### KOL-EXCL-01 · 競品排他
- dimension: TERM
- position: 合作上線前後各 [填寫：30] 天內，網紅不推廣直接競品。
- fallback: 只限同品類、同價位的競品。
- walk_away: 要求網紅超過 [填寫：12] 個月不得與任何同業合作，或我方承諾不與其他網紅合作。→ R3
- why: 合理期間的排他是保護投資；過長或反向的排他沒有必要。
- law: —
- state: template · source: ecommerce-tw@0.1.0 · approved_by: — · date: —

### KOL-MORAL-01 · 道德條款
- dimension: ETH
- position: 網紅發生重大爭議時，我方可終止合作、停止使用內容、不付未付款項。
- fallback: —
- walk_away: —
- why: 品牌形象的損失沒辦法用錢補回來，提前約定退出比事後爭執好。
- law: —
- state: template · source: ecommerce-tw@0.1.0 · approved_by: — · date: —

### KOL-GIVE-01 · 網紅辦的抽獎與贈品
- dimension: COMP
- position: 由我方提供活動辦法（資格、名額、期間、領獎方式、稅務），網紅照公告；得獎者資料由網紅轉交時，只用於寄送贈品。
- fallback: —
- walk_away: 條件只說「留言就抽」而沒有其他說明；或網紅把留言者資料交給我方做行銷。→ S2、R2
- why: 贈獎條件不清楚是公平會常見的處分類型；抽獎名單也是個資（EC-30、EC-20）。
- law: EC-30 · EC-20
- state: template · source: ecommerce-tw@0.1.0 · approved_by: — · date: —

## 聯盟行銷與推薦分潤

### AFF-TIER-01 · 只有一層
- dimension: COMP
- position: 只依推薦者本人帶來的訂單分潤；不依其下線帶來的業績分潤。
- fallback: —
- walk_away: 推薦者可以招募下線並抽成，或要先買商品才能成為推薦者。→ S2
- why: 多層次的分潤結構可能構成多層次傳銷，須先向主管機關報備並遵守該法（EC-32）。
- law: EC-32
- state: template · source: ecommerce-tw@0.1.0 · approved_by: — · date: —

### AFF-CLAW-01 · 退貨扣回
- dimension: REF
- position: 分潤在訂單過了七日解除期與退貨處理完成後才計算。
- fallback: 先預付分潤，退貨時由下期扣回。
- walk_away: 下單即付分潤且不能扣回。
- why: 消費者可以七天內無理由退貨（EC-02）。
- law: EC-02
- state: template · source: ecommerce-tw@0.1.0 · approved_by: — · date: —

### AFF-CONDUCT-01 · 推廣方式
- dimension: ETH
- position: 推薦者不得競價購買我方品牌關鍵字、不得濫發訊息、不得自行做功效宣稱、須揭露推薦關係。
- fallback: —
- walk_away: —
- why: 推薦者的話同樣可能被認為是我們的廣告。
- law: EC-30
- state: template · source: ecommerce-tw@0.1.0 · approved_by: — · date: —
