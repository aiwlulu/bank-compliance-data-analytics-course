# 銀行法遵資料分析實戰課程

一套為臺灣銀行業法遵、洗錢防制與內部稽核人員設計的免費自學課程。從風險問題出發，用最精簡的 Excel、SQL、Python 與 Power BI 完成可解釋、可驗證、可放入作品集的分析案例。

**正式站：** [開始學習](https://bank-compliance-data-analytics-course.pages.dev/)

技術不是主角。AI 可以協助草擬公式、查詢與程式碼；學習者要負責定義風險、檢查資料、驗證結果、處理誤報與漏報，並向覆核者說明限制。

> 本課程僅供教育與作品集練習，屬非法律意見、非監理意見，也不是個案處理建議。法規可能修正，實務使用前應查閱最新官方來源並依所屬機構政策覆核。

## 課程地圖

| 章節 | 主題 | 主要產出 |
|---|---|---|
| CH0 | 法遵分析思維與 AI 協作 | 風險假設與安全使用檢核 |
| CH1 | 臺灣法遵與國際框架 | 責任矩陣與規範對照 |
| CH2 | 銀行資料、隱私與治理 | 資料模型與保護評估 |
| CH3 | Excel 資料品質 | 品質報告與控制底稿 |
| CH4 | SQL 法遵查詢 | 指標與例外佇列 |
| CH5 | KYC、CDD、EDD | 客戶風險分級作品 |
| CH6 | AML 交易監控 | 情境規則與誤報分析 |
| CH7 | 制裁、PEP 與名單篩檢 | 候選比對與覆核設計 |
| CH8 | Power BI 管理報告 | 法遵主管儀表板 |
| CH9 | 驗證與 Capstone | 完整 Case Study |

全課包含 20 堂核心講解、40 支延伸影片與 3 項分析原則。每個單元都包含決策重點、AI 使用邊界、實作驗收與有查核日期的官方來源；影片可從課程地圖直接開啟，也可在「專注學習」模式依序觀看。

## 四個作品集專案

- [KYC 客戶風險分級](portfolio/kyc-risk-rating/brief.md)
- [AML 交易監控與誤報分析](portfolio/aml-monitoring/brief.md)
- [制裁名單模糊比對](portfolio/sanctions-screening/brief.md)
- [法遵管理儀表板](portfolio/compliance-dashboard/brief.md)

從[作品集說明](portfolio/README.md)與[共用 Case Study 範本](portfolio/case-study-template.md)開始。所有練習只使用 `datasets/` 的 100% 合成資料；完整限制請讀[資料字典](datasets/DATA_DICTIONARY.md)。

## 最小技術路徑

SQL 與 Python 範例在 [labs](labs/README.md)。名稱比對示例不需要安裝第三方套件：

```bash
python3 labs/name_screening.py datasets/synthetic_screening.csv
```

AI 產生的公式或程式至少要檢查資料粒度、NULL、重複紀錄、時間邊界、小樣本手算與人工覆核點。

## 本機執行

需要 Python 3.11 以上與 [uv](https://docs.astral.sh/uv/)：

```bash
make build
make serve
```

開啟 `http://localhost:8899`。學習進度只保存在瀏覽器 local storage，不需要帳號。

品質檢查：

```bash
python3 -m unittest discover -s tests -v
node --test tests/render.test.mjs
make check
```

## 來源政策

法規主張優先引用金管會主管法規系統、全國法規資料庫、FATF、Basel Committee 與 Wolfsberg Group 等第一手來源。每筆來源記錄查核日期；門檻、參數與教學結果不包裝成法定要求。找不到可靠來源時應保留不確定性，而不是請 AI 補出看似合理的規則。

## 專案文件

- [產品原則](PRODUCT.md)
- [設計規範](DESIGN.md)
- [課程設計文件](docs/plans/2026-08-02-bank-compliance-data-analytics-course-design.md)
- [實作計畫](docs/plans/2026-08-02-bank-compliance-data-analytics-course.md)

程式碼採 MIT License；外部法規與指引的權利歸原發布機構所有。
