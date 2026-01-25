## 🧪 Purpose
## ETL Overview
This project validates a sample ETL pipeline where sales data is extracted from a CSV file,
validated against business and data quality rules, and prepared for loading into analytics systems.


## 🧪 Data Validation Test Cases

| Test Case ID | Validation Area | Description | Severity | Expected Result |
|-------------|-----------------|-------------|----------|-----------------|
| TC-01 | Schema Validation | Verify all expected columns exist | High | Fail if any column is missing |
| TC-02 | Schema Validation | Detect unexpected extra columns | Low | Log warning |
| TC-03 | Null Validation | Mandatory columns are not null | High | Fail if nulls found |
| TC-04 | Duplicate Check | Order ID uniqueness | Medium | Fail if duplicates exist |
| TC-05 | Business Rules | Sales ≥ 0 and Quantity > 0 | High | Fail on invalid values |
| TC-06 | Business Rules | Discount between 0 and 1 | Low | Log warning |
| TC-07 | Date Validation | Ship Date ≥ Order Date | High | Fail if invalid |
| TC-08 | Date Validation | No future Order Dates | Medium | Log warning |
| TC-09 | Data Volume | Dataset not empty | High | Fail if zero rows |
| TC-10 | Outlier Detection | Abnormal Sales values | Medium | Flag anomalies |
