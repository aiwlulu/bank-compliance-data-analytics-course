-- KYC risk-rating 教學示例。
-- PARAMETERS: :high_weight, :medium_weight, :pep_weight, :unverified_weight
-- 權重必須由風險評估、核准程序與敏感度測試決定。

WITH scored AS (
  SELECT
    customer_id,
    (CASE country_risk WHEN 'high' THEN :high_weight WHEN 'medium' THEN :medium_weight ELSE 0 END)
    + (CASE product_risk WHEN 'high' THEN :high_weight WHEN 'medium' THEN :medium_weight ELSE 0 END)
    + (CASE WHEN pep_flag = 'true' THEN :pep_weight ELSE 0 END)
    + (CASE WHEN beneficial_owner_verified = 'false' THEN :unverified_weight ELSE 0 END)
      AS risk_score,
    kyc_review_due
  FROM synthetic_customers
)
SELECT customer_id, risk_score, kyc_review_due
FROM scored
ORDER BY risk_score DESC, kyc_review_due, customer_id;

