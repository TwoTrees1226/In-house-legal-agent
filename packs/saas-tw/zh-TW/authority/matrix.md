---
file: authority/matrix
applies_to_bu: all
currency: TWD
state: template
thresholds:
  sell: { X: "[填寫：建議起點 500,000]", Y: "[填寫：建議起點 3,000,000]" }
  buy:  { X: "[填寫：建議起點 200,000]", Y: "[填寫：建議起點 1,000,000]" }
last_reviewed: "[填寫：日期]"
---

# 核准權限表（Authority Matrix）

> 本檔是說明。實際生效的門檻與核准人在 `authority.toml`；兩者不一致時以 `authority.toml` 為準。

**這張表只回答一個問題：誰可以決定。** 不回答條款好不好——那是 playbook 和風險分級的事。

## 怎麼讀

- 先依合約類型找到 `decision_type`，再依金額落在哪一段，找到核准人。
- **金額和風險，取比較嚴的那一個。** 一份 5 萬元的合約，只要碰到 `reserved.md` 的任何一條，就不看金額，直接走保留事項那一列。
- `legal_role`：`none`＝不需法務窗口；`review`＝法務窗口要看過並留下意見，但不能否決；`consent`＝法務窗口（或外部律師）不同意就不能簽。
- 沒有專職法務的公司，「法務窗口」指被指定負責合約流程的人（常見是營運長或財務長）；`consent` 等級的事項，法務窗口應諮詢外部律師。
- 每一列的 `confidence`：`template`（本包預設）→ `reconstructed`（從過去實際簽約紀錄推回來）→ `instructed`（董事會或 CEO 明確授權）。

## 金額怎麼算

| 合約 | 金額基礎 |
|---|---|
| 賣方（客戶合約） | **合約總值（TCV）**：承諾期間內的全部費用，含一次性導入費；自動續約不算進首期，但續約條件另看 |
| 買方（採購） | **首期承諾總額**；有最低採購量者，以最低承諾額計；自動續約且無法在首期屆滿前退出者，算兩期 |
| 無對價合約（NDA、合作備忘錄、免費試用） | 金額為零**不代表風險為零**，一律另看保留事項 |
| 框架合約（MSA、總約） | 以**預估未來一年訂單總額**計，不是以第一張訂單計 |

`[填寫]` X、Y 門檻。建議起點是給 20–80 人、年營收數千萬到兩億元的公司；**請用你們過去二十份已簽合約實際的簽署人與金額校正**，見 `setup` 第二題。

## 主表

角色以職稱填寫，不填人名（人名放在 `room.toml`，且只依明確指示填寫）。

| decision_type | 說明 | ≤ X | X – Y | > Y | legal_role | confidence |
|---|---|---|---|---|---|---|
| `sell.subscription.standard` | 用我方訂閱條款，**一字未改** | 業務主管 | 業務主管＋財務 | CEO | none | template |
| `sell.subscription.negotiated` | 用我方條款，但有修改 | 業務主管＋法務窗口 | CEO＋法務窗口 | CEO＋法務窗口 | review | template |
| `sell.customer_paper` | 用客戶的合約或採購條款 | 業務主管＋法務窗口 | CEO＋法務窗口 | CEO＋法務窗口（建議外部律師） | consent | template |
| `sell.pilot` | 試用、POC、概念驗證 | 業務主管 | CEO | CEO | review | template |
| `sell.custom_dev` | 含客製開發、導入專案、SOW | 業務主管＋技術主管 | CEO＋技術主管 | CEO＋技術主管＋法務窗口 | review | template |
| `sell.dpa` | 客戶要求的個資委託處理約定 | 個資負責人 | 個資負責人＋法務窗口 | 同左 | review | template |
| `buy.saas` | 採購 SaaS 工具、軟體授權 | 部門主管 | 部門主管＋財務 | CEO＋財務 | none（≤Y）／review（>Y） | template |
| `buy.cloud_infra` | 雲端基礎設施、資料中心、CDN | 技術主管 | 技術主管＋財務 | CEO＋技術主管＋財務 | review | template |
| `buy.contractor` | 外包開發、自由工作者、顧問 | 部門主管 | 部門主管＋財務 | CEO | review | template |
| `nda.mutual_our_paper` | 我方 NDA 範本，一字未改 | 任一主管 | — | — | none | template |
| `nda.other` | 對方的 NDA，或改過的我方 NDA | 法務窗口 | — | — | review | template |
| `marketing.publicity` | 使用客戶商標、案例、新聞稿 | 行銷主管 | — | — | none | template |
| `amend.or.renew` | 修約、續約、提前終止、不續約通知 | 依原合約類型 | 依原合約類型 | 依原合約類型 | 依原合約類型 | template |
| `legal.respond` | 回覆資安問卷、廠商盡職調查問卷、個資當事人請求 | 個資負責人／技術主管 | — | — | review | template |
| `advice.engage_external` | 委任外部律師、會計師意見 | 法務窗口 ≤ [填寫：5 萬] | CEO | CEO | — | template |

## 風險接受（risk.accept）

這幾列和金額表**一起看，取較高者**。風險層級（X0–X3）由 `review` 依「影響程度」決定，**機率不會降低層級**。

| decision_type | 層級 | 誰可以接受 | 必要紀錄 |
|---|---|---|---|
| `risk.accept.X0` | 低，標準條款 | 該合約的核准人 | 無 |
| `risk.accept.X1` | 中高、有上限 | 業務主管（或部門主管）＋法務窗口 | 接受紀錄五要素 |
| `risk.accept.X2` | 嚴重，或無上限 | CEO＋法務窗口，建議外部律師意見 | 接受紀錄五要素 |
| `risk.accept.X3` | 涉及主管機關、執照、或可能危及公司存續 | CEO＋董事會（或全體董事）＋外部律師 | 接受紀錄五要素＋董事會紀錄 |

接受紀錄五要素：一句話說清楚曝險 · 層級 · 為什麼接受（用業務的話寫）· 什麼可以降低它 · 誰接受、日期。**只寫「已核准」不算紀錄。**

## 保留事項（不看金額）

| decision_type | 觸發 | 誰決定 | legal_role |
|---|---|---|---|
| `reserved.R1`–`reserved.R6`、`reserved.S1`–`reserved.S2` | 見 `reserved.md` | CEO | consent |

## 無律師模式

這個包預設公司**沒有律師**。審閱流程原本需要律師的地方（G2 定立場、G4 對外寄送、G5 放行簽署、X0 風險接受、`legal_role`），在本包一律由「法務窗口」承擔，並遵守下面三條。

### 1. 誰是法務窗口

[填寫：職稱，建議營運長或財務長；CEO 不宜兼任，因為 CEO 常是核准人，同一人審自己核准的案子等於沒審]

**每一筆紀錄都要標明：** `reviewed_by_role: 法務窗口（非法律專業）`。不可寫成「法務已審」。這一欄是為了以後真的有律師時，知道哪些決定需要回頭看。

### 2. 什麼時候一定要買外部律師意見

不是「看起來嚴重」，而是下列結構條件任一成立：

| # | 條件 | 理由 |
|---|---|---|
| E1 | 觸發 `reserved.md` R1、R2、R4、R5 任一條，且對方不接受我方退讓底線 | 這四類錯了很難回頭：無上限責任、智財與資料移轉、外國法與外國法院、主管機關 |
| E2 | 風險層級 X2 以上，且有界測試有任一題答不出來 | 不知道上限在哪，就不知道在接受什麼 |
| E3 | 準據法或管轄不是台灣 | 本包的台灣法依據全部失效 |
| E4 | 收到存證信函、律師函、法院或主管機關文書 | 有法定期限，且回覆本身就是立場 |
| E5 | 合約要給董事會或股東會決議（例如讓與全部或主要部分營業或財產，公司法 §185） | |
| E6 | 投資、借款、股權、併購文件 | 本包不涵蓋 |

**`escalation.toml` 裡的鍵：** E1 `reserved_fallback_rejected`；E2 `exposure_unbounded`；E3 `foreign_governing_law`（R4 的點選式條款例外在此同樣適用：向大型廠商以不可協商的線上條款採購、金額在 `carve_out_max_value` 以內，不觸發本條）；E4 `litigation_or_threat` 與 `regulator_or_authority_contact`；E5 `shareholder_or_board_resolution`；E6 `financing_or_ma_document`。

外部律師預算：`advice.engage_external` 那一列。**先核好每年預算額度**，升級才不會卡在誰付錢。[填寫：年度預算 ______；常用律師事務所 ______]

### 3. 系統在無律師模式下可以說到哪裡

| 可以說 | 不可以說 |
|---|---|
| 「這條和你們的 playbook 立場不同，差在這裡」 | 「這份可以簽」 |
| 「這條觸發保留事項 R1，依權限表要 CEO 決定」 | 「這個風險不大，接受沒關係」 |
| 「依民法 §222，這種免責約定通常無效，原因是…」 | 「法院一定會這樣判」 |
| 「這一條符合 E1，建議找外部律師」 | 用 `template` 或 `proposed` 立場當成公司已決定的立場 |

**`template` 或 `proposed` 狀態的 playbook 列，永遠不能單獨讓一份合約變 GREEN。** 它只能在 G2 提供「建議從這裡開始談」。

## 兩個一定會被問的問題

**「CEO 自己簽的合約要誰核准？」** 權限表約束的是「公司」，不是只約束員工。CEO 簽保留事項，仍應留下接受紀錄，並在下次董事會報告。超出公司法或章程授權範圍的（例如讓與全部或主要部分營業或財產，公司法 §185），需要股東會。

**「寫好的權限和實際上誰在簽不一樣怎麼辦？」** 這是建立這張表最有價值的發現。**不要默默改其中一邊**：把落差列出來，由 CEO 決定是改表，還是改做法。
