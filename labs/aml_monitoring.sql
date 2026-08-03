-- AML transaction-monitoring 教學示例。
-- PARAMETERS: :amount_threshold, :count_threshold, :window_start, :window_end
-- 金額與筆數僅供敏感度練習，正式參數須另行評估與核准。

SELECT
  customer_id,
  COUNT(*) AS transaction_count,
  SUM(amount_twd) AS total_amount_twd,
  SUM(CASE WHEN cross_border = 'true' THEN 1 ELSE 0 END) AS cross_border_count,
  'parameterised_training_scenario' AS alert_reason
FROM synthetic_transactions
WHERE transaction_date >= :window_start
  AND transaction_date < :window_end
GROUP BY customer_id
HAVING SUM(amount_twd) >= :amount_threshold
    OR COUNT(*) >= :count_threshold
ORDER BY SUM(amount_twd) DESC;
