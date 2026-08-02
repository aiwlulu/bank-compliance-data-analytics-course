# 合成資料字典

本目錄資料均為 **100% 合成**：姓名、代碼、日期、金額、風險標記與案件結果皆為虛構，不源自任何真人、金融機構或真實案件。資料只供教學與作品集練習，**不得用於真實客戶判斷**、疑似交易申報、制裁決策或正式模型校準。

## 資料集

- `synthetic_customers.csv`：KYC 風險因子與覆核到期日。
- `synthetic_transactions.csv`：AML 情境用交易事件；金額不代表法定或建議門檻。
- `synthetic_screening.csv`：名稱變體測試；`expected_match` 是測試標籤，不是制裁判定。
- `synthetic_alerts.csv`：儀表板用 alert 生命週期與處理結果。

所有資料都有 `synthetic_record=true`。作品集若要擴充資料，應維持虛構識別碼，避免使用真實姓名、帳號、地址、案件敘述或內部參數。

