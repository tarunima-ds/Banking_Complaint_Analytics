-- =============================================
-- Banking Complaint Analytics Queries
-- =============================================

-- 1. Total Complaints

SELECT COUNT(*) AS total_complaints
FROM complaints;


-- 2. Complaints by Bank

SELECT
    bank,
    COUNT(*) AS total
FROM complaints
GROUP BY bank
ORDER BY total DESC;


-- 3. Complaints by State

SELECT
    state,
    COUNT(*) AS complaints
FROM complaints
GROUP BY state
ORDER BY complaints DESC;


-- 4. Complaint Category Distribution

SELECT
    category,
    COUNT(*) AS total
FROM complaints
GROUP BY category
ORDER BY total DESC;


-- 5. Average Resolution Days

SELECT
    AVG(resolution_days) AS avg_resolution_days
FROM complaints;


-- 6. High Priority Pending Complaints

SELECT
    complaint_id,
    bank,
    state,
    category,
    resolution_days
FROM complaints
WHERE priority='High'
AND status='Pending';


-- 7. Complaint Channels

SELECT
    channel,
    COUNT(*) AS complaints
FROM complaints
GROUP BY channel
ORDER BY complaints DESC;


-- 8. Public vs Private Banks

SELECT
    bank_type,
    COUNT(*) AS complaints
FROM complaints
GROUP BY bank_type;


-- 9. Average Resolution by Category

SELECT
    category,
    ROUND(AVG(resolution_days),2) AS avg_days
FROM complaints
GROUP BY category
ORDER BY avg_days DESC;


-- 10. Monthly Complaint Trend

SELECT
    DATE_TRUNC('month', complaint_date) AS month,
    COUNT(*) AS complaints
FROM complaints
GROUP BY month
ORDER BY month;


-- Dashboard KPI Queries

SELECT COUNT(*) AS total_complaints
FROM complaints;

SELECT ROUND(AVG(resolution_days),2)
FROM complaints;

SELECT status, COUNT(*)
FROM complaints
GROUP BY status;

SELECT category, COUNT(*)
FROM complaints
GROUP BY category
ORDER BY COUNT(*) DESC;

SELECT state, COUNT(*)
FROM complaints
GROUP BY state
ORDER BY COUNT(*) DESC;

SELECT bank, COUNT(*)
FROM complaints
GROUP BY bank
ORDER BY COUNT(*) DESC;

SELECT priority, COUNT(*)
FROM complaints
GROUP BY priority;