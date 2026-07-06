-- Total complaints
SELECT COUNT(*) AS total_complaints
FROM complaints;

-- Average resolution days
SELECT ROUND(AVG(resolution_days),2) AS avg_resolution_days
FROM complaints;

-- Complaint status
SELECT status, COUNT(*)
FROM complaints
GROUP BY status
ORDER BY COUNT(*) DESC;

-- Top complaint categories
SELECT category, COUNT(*) AS complaints
FROM complaints
GROUP BY category
ORDER BY complaints DESC;

-- Top states
SELECT state, COUNT(*) AS complaints
FROM complaints
GROUP BY state
ORDER BY complaints DESC
LIMIT 10;

-- Top banks
SELECT bank, COUNT(*) AS complaints
FROM complaints
GROUP BY bank
ORDER BY complaints DESC
LIMIT 10;