-- =====================================================
-- Banking Complaint Analytics Views
-- =====================================================

---------------------------------------------------------
-- Overall Complaint Summary
---------------------------------------------------------

CREATE OR REPLACE VIEW vw_complaint_summary AS

SELECT

    COUNT(*) AS total_complaints,

    ROUND(AVG(resolution_days),2) AS avg_resolution_days,

    SUM(CASE WHEN status='Resolved' THEN 1 ELSE 0 END) AS resolved,

    SUM(CASE WHEN status='Pending' THEN 1 ELSE 0 END) AS pending,

    SUM(CASE WHEN status='Rejected' THEN 1 ELSE 0 END) AS rejected

FROM complaints;

---------------------------------------------------------
-- Category-wise Complaints
---------------------------------------------------------

CREATE OR REPLACE VIEW vw_category_summary AS

SELECT

    category,

    COUNT(*) AS total_complaints

FROM complaints

GROUP BY category

ORDER BY total_complaints DESC;

---------------------------------------------------------
-- State-wise Complaints
---------------------------------------------------------

CREATE OR REPLACE VIEW vw_state_summary AS

SELECT

    state,

    COUNT(*) AS total_complaints

FROM complaints

GROUP BY state

ORDER BY total_complaints DESC;

---------------------------------------------------------
-- Bank-wise Complaints
---------------------------------------------------------

CREATE OR REPLACE VIEW vw_bank_summary AS

SELECT

    bank,

    COUNT(*) AS total_complaints,

    ROUND(AVG(resolution_days),2) AS avg_resolution_days

FROM complaints

GROUP BY bank

ORDER BY total_complaints DESC;

---------------------------------------------------------
-- Monthly Complaint Trend
---------------------------------------------------------

CREATE OR REPLACE VIEW vw_monthly_trend AS

SELECT

    DATE_TRUNC('month', complaint_date) AS complaint_month,

    COUNT(*) AS total_complaints

FROM complaints

GROUP BY complaint_month

ORDER BY complaint_month;

---------------------------------------------------------
-- Priority Distribution
---------------------------------------------------------

CREATE OR REPLACE VIEW vw_priority_distribution AS

SELECT

    priority,

    COUNT(*) AS total_complaints

FROM complaints

GROUP BY priority

ORDER BY total_complaints DESC;