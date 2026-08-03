# 精簡實作 Labs

這裡不是完整程式設計課。每份範例只示範作品集需要的最小技術，建議先閱讀對應的 `portfolio/*/brief.md`，寫下風險假設與期待輸出，再執行程式。

SQL 初學請依序練習 `SELECT`、`WHERE`、`ORDER BY`、`COUNT`／`SUM`、`GROUP BY`，最後才加入單一 `JOIN`。CTE 與視窗函數不是完成入門案例的前置條件，等基本查詢能用小樣本手算驗證後再學即可。

## AI 產出驗證清單

不論查詢或程式是否由 AI 草擬，都要人工檢查：

- 輸入與輸出的資料粒度是否一致。
- `NULL`、空字串與未知值是否被錯誤排除。
- join 是否造成重複紀錄或金額膨脹。
- 日期、時區與觀察窗的時間邊界是否清楚。
- 小樣本能否手算重現，且結果是否保留人工覆核點。

## 執行名稱篩檢範例

```bash
python3 labs/name_screening.py datasets/synthetic_screening.csv
```

輸出只是候選排序，不是最終制裁、PEP 或客戶風險判斷。
