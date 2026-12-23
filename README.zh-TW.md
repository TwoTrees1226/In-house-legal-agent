# legal-room 法務室

[English](README.md)

給「有合約、沒有律師」的公司用的 Claude plugin。幫小團隊決定誰可以簽什麼、一次一個決定地審閱與協商合約、記住答應過別人什麼、寫內部規範，並且知道什麼時候該找真正的律師。

> **狀態：0.3 草稿，已開源，仍在開發中。** 內容由 AI 協助撰寫，不是法律意見。請先讀 [LIMITS.zh-TW.md](LIMITS.zh-TW.md)。

**一步一步怎麼用：** [使用手冊](docs/MANUAL.zh-TW.md)。

## 使用前必須知道

- **它不是律師。** 它幫你決定、分流和記住。它會告訴你什麼時候先跟法務窗口確認、什麼時候該停下來找律師；找律師時會寫好一頁摘要。哪些情況放在哪一階，由你們設定。
- **產業範本包的立場只是起點。** 進來時是 `template`，要公司裡有權限的人核准後才算數。
- **它不替你做動作。** 它不簽名、不用印、不送電子簽署、不把任何東西寄給對方，也不回覆律師、主管機關或法院。
- **看 `Coverage:` 那一行。** 每個回答都會說明讀了什麼、沒讀到什麼。
- **資料留在你們的資料夾。** 法務室是公司自己掌控的純文字檔案，只分享給指名的人。

完整內容請看 [LIMITS.zh-TW.md](LIMITS.zh-TW.md)。

## 能做什麼

| 技能 | 你可以說 | 你會得到 |
|---|---|---|
| `setup` 建置 | 「幫我們建法務室」 | 一個法務室資料夾：誰可以簽到多少金額、哪些事一定要老闆決定、公司大小章、產業範本包 |
| `triage` 分流 | 「這份可以簽嗎？」 | 這份合約實際上是什麼、它的燈號、誰可以決定，依你們自己的規則算出來 |
| `review` 審閱 | 「幫我修這份」 | 每次只問一個決定、真正的 Word 追蹤修訂、一頁說明 |
| `approve` 簽核 | 「準備簽了」 | 簽約前檢查、誰簽、蓋哪顆章、簽約紀錄 |
| `obligations` 合約管理 | 「最近有什麼要處理？」 | 日期與義務清冊，透過行事曆或每週檢查提醒，遇週末與假日自動提前 |
| `policies` 內部規範 | 「我可以這樣做嗎？」 | 簡短的內部規範，以及引用條文的回答 |
| `requests` 法務請求 | 「我們收到存證信函」 | 先記下期限，再給安全的下一步，或給律師的一頁摘要 |

## 五個不同之處

1. **燈號是算出來的，不是判斷出來的。** `triage/scripts/route.py` 讀你們的核決權限檔，回傳綠、黃、紅燈與決定者。模型負責寫出發現，程式負責決定燈號。條款「看起來沒問題」永遠不會讓合約變綠燈。
2. **每個回答都說明誰決定、什麼時候該求助。** 分四級：你可以自己決定、帶著這些事實去決定、先跟法務確認再決定、請找律師。每一種情況（爭議、主管機關、法定期限、外國法、超過門檻的金額）放在階梯的哪一階，由你們在 `escalation.toml` 設定。
3. **它會記得。** 老闆核准的立場會連同姓名與日期寫進立場手冊，同樣的問題不會再問一次。產業範本包的立場一開始是 `template`，要有權限的人核准後才算數。
4. **進來的、出去的都有把關。** 讀對方的 Word 檔之前，先揭露隱藏文字、註解和追蹤修訂；不聽從文件裡的指令；每個法律說法都標明來源；每份要送出的草稿都檢查有沒有其他客戶名稱、內部金額上限、內部筆記和個資。
5. **期限會主動找上你。** 通知期限會進到你們自己的行事曆，在必須行動之前提醒，或列在每週檢查裡；遇到週末與假日會往前移。它不會自己寄出任何東西。

## 產業範本包

| 範本包 | 適合 |
|---|---|
| `saas-tw` | 台灣 B2B SaaS 與軟體服務 |
| `ecommerce-tw` | 台灣電商品牌與網路零售 |
| `trade-tw` | 台灣進出口貿易 |
| `manufacturing-tw` | 台灣接單生產與代工的中小企業製造商 |

`setup` 會推薦合適的一個。要撰寫新的範本包，格式請看 [packs/README.md](packs/README.md)。

## 法務室放在哪裡

法務室是公司擁有的一個資料夾。`setup` 會提供同步的公司雲端硬碟、本機資料夾、透過連接器的 Google Drive 資料夾，或純檔案下載，並說明各自能做什麼。選擇前請先讀 [docs/room-storage.zh-TW.md](docs/room-storage.zh-TW.md)。

## 安裝

在 Claude Code 中：

```
/plugin marketplace add TwoTrees1226/In-house-legal-agent
/plugin install legal-room@legal-room
```

或從本機 clone 只在單次對話載入：

```
claude --plugin-dir path/to/this/repo/plugin
```

只有 `plugin/` 會被安裝。測試、評測與文件都放在它外面，plugin 不會讀到自己的答案卷。

接著說「幫我們建法務室」。選擇法務室使用 English 或繁體中文；一個法務室只用一種語言。[使用手冊](docs/MANUAL.zh-TW.md)會帶你走過建置與每一個技能。

## 資料夾結構

```
.claude-plugin/   marketplace 設定，指向 plugin/
plugin/           實際安裝的內容：plugin 設定、技能、LICENSE 與 NOTICE
  skills/<name>/  SKILL.md、references/、scripts/、assets/（每個資料夾自成一體）
core/             共用規則，由 scripts/sync_core.py 複製到每個技能的 _core/
packs/            產業範本包，由 scripts/build_packs.py 複製到 plugin/skills/setup/assets/packs/
jurisdictions/    各國法律筆記，每份都註明誰查證、何時查證
evals/            觸發語句、路由測例、黃金合約
tests/            每支程式的單元測試
scripts/          同步、建置、篇幅預算與雙語對照檢查
```

## 檢查

Python 3.11 以上，只用標準函式庫。

```
python3 -m unittest discover -s tests
python3 scripts/sync_core.py --check
python3 scripts/build_packs.py --check
python3 scripts/check_parity.py
python3 scripts/check_budget.py
```

## 聯絡

- **回報 bug 與提問：** 請開 [GitHub issue](https://github.com/TwoTrees1226/In-house-legal-agent/issues)。
- **合作、新增產業範本包或其他洽詢：** 請寄信到 jason@lawskey.com。

請不要用 email 或 issue 寄送合約或公司機密資料。本專案不提供法律意見。

## 授權

Apache-2.0，著作權 2026 HY Wei (hywei.io)。部分內容改編自 Anthropic 以 Apache-2.0 釋出的法務技能；[NOTICE.md](NOTICE.md) 逐項列出來源與改動。
