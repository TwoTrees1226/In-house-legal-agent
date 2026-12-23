# 權限檔案

這四個檔案由程式讀取。保持純文字，只改數值；說明寫在這裡，不寫在檔案裡。

## authority.toml

依金額決定誰可以做決定。三段金額級距，每段填入 `max_value` 與 `decider`。超過最後一段的金額，由最高一段的決定者決定。每一段都有決定者之前，`status` 維持 `"unconfigured"`；在那之前，每份合約都是紅燈。

依合約類型分流的公司（產業範本包會填好）另有 `[thresholds.<side>]` 與 `[[row]]`。合約的 `decision_type` 有對應的 row 時，以 row 為準，不使用金額級距。每個 row 的決定者比該方門檻多一位；只有一位決定者的 row 不需要金額。

```toml
[thresholds.sell]
bands = [500000, 3000000]

[[row]]
decision_type = "sell.customer_paper"
side = "sell"
deciders = ["業務主管 + 法務窗口", "執行長 + 法務窗口", "執行長 + 法務窗口"]

[[row]]
decision_type = "nda.mutual_our_paper"
deciders = ["任一主管"]
```

## reserved.toml

不論金額大小，都要決定者點頭的事項。校準，不要重寫：關掉確實不適用的、填入數字（0 代表尚未設定），產業專屬事項最多加兩項：`S1`、`S2`。

## escalation.toml

任何一個啟用的觸發條件成立，答案就是「請問律師」。觸發條件只看結構，不看「看起來嚴不嚴重」。`amount_above` 是外部律師費用超過多少要決定者核准。

## chops.toml

每顆章或簽署憑證由誰保管、誰可以核准使用。
