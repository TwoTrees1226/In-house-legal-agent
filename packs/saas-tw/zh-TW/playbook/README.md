---
file: playbook/README
pack: saas-tw
---

# Playbook：格式與使用規則

Playbook 記的是**公司的立場**：每一種合約、每一個風險維度，我們要求什麼、最多讓到哪、什麼絕對不接受。

## 每一列長這樣

```
### SUB-LIA-01 · 責任上限
- dimension: liability & indemnification
- position: 我們開口要的
- fallback: 對方不接受時，我們最多讓到這裡
- walk_away: 到這裡就不簽，或升級到保留事項
- why: 為什麼（給業務看的白話）
- law: 台灣法依據，對應 jurisdictions/TW.md 的列
- state: template | proposed | observed | approved
- source: saas-tw@0.1.0
- approved_by: （職稱，不寫人名）
- date:
```

`id` 的格式：`<合約類型>-<維度代碼>-<序號>`。合約類型代碼：`SUB` 自家訂閱 · `CPP` 客戶採購版 · `DPA` 個資委託 · `NDA` 保密 · `VND` 採購 SaaS／雲端 · `CTR` 外包與自由工作者。

## 狀態語意（最重要的一段）

| 狀態 | 意思 | 能支持 GREEN？ |
|---|---|---|
| `template` | 本包提供的起點，附理由；公司還沒決定 | **不能**，分流時視同沒有 approved 列（R6） |
| `proposed` | 公司有人順口說過「我們都這樣做」，等下次確認 | 不能 |
| `observed` | 「我們簽過這樣的」，是證據 | 不能 |
| `approved` | 有權限的人說「我們會再簽這樣的」，有職稱與日期 | 可以 |

升級路徑：`template` 或 `proposed` → 在真實合約的 G2／G3 關卡被決定 → 改寫成 `approved`，同一個 turn 寫回。若決定的內容和建議立場不同，改寫 position／fallback／walk_away，保留 `source` 以便日後比對。

## 在 G2 怎麼問負責人

回答的人通常不是律師。所以不要問「你接受這條 indemnity 嗎」，而是給**選項與各自後果**，一次一題：

> 客戶要求我們對資料外洩負無上限責任（觸發 R1）。三個選項：
> (a) 堅持 12 個月費用上限：最可能被接受，但這個客戶可能要多談一輪；
> (b) 退到資料外洩另設 3 倍上限：成交機會高，最壞情況要賠約 [金額]；
> (c) 不讓步並找外部律師（E1）：最穩，但多花約一週與律師費。
> 你選哪一個？

選定的那一項寫回成 `approved`，同一個 turn 完成。`template` 立場只是 (a)(b)(c) 的來源，不是答案。

## 十八維度索引

Playbook 的分類和 `review` 的評分用同一套十八維度，一個風險和一列立場不用翻譯就能對上。

| 類別 | 維度 | 代碼 |
|---|---|---|
| 法律／法規 | 準據法與爭議解決 · 智財歸屬與授權 · 保密與營業秘密 · 法遵（個資、出口管制、洗錢防制） · 責任與補償 | `LAW` `IP` `CONF` `COMP` `LIA` |
| 商譽 | 公開宣傳、聯合行銷、商標使用 · 道德條款 | `PUB` `ETH` |
| 營運 | 服務交付與 SLA · 變更管理與範圍蔓延 · 終止、自動續約、退場 · 不可抗力與營運持續 | `SLA` `CHG` `TERM` `FM` |
| 人員 | 讓與與轉包 · 關鍵人員依賴 · 僱傭責任轉嫁 | `ASGN` `KEY` `EMP` |
| 財務 | 付款、幣別、稅 · 退款、追回、罰則 · 價格調整 · 稽核與財務透明 | `PAY` `REF` `PRICE` `AUD` |

每份 playbook 只寫該合約類型**真的會談到**的維度。沒寫到的維度，分流時一樣要掃，缺了就是 R6。

## 本包的 playbook

| 檔案 | 立場 | 適用 |
|---|---|---|
| `saas-subscription-sell.md` | 賣方 | 用我方訂閱條款 |
| `customer-paper-sell.md` | 賣方 | 客戶給的合約或採購條款 |
| `dpa-processor.md` | 賣方（我方為受託者） | 客戶要求的個資委託處理約定 |
| `nda.md` | 雙向 | 保密協議 |
| `vendor-saas-buy.md` | 買方 | 採購 SaaS、雲端 |
| `contractor-dev-buy.md` | 買方 | 外包開發、自由工作者、顧問 |
