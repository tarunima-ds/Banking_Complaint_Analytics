-- =====================================================
-- Banking Complaint Analytics Database Schema
-- =====================================================

DROP TABLE IF EXISTS complaints;

CREATE TABLE complaints (

    complaint_id INT PRIMARY KEY,

    complaint_date DATE,

    resolved_date DATE,

    status VARCHAR(20),

    priority VARCHAR(20),

    resolution_days INT,

    sla_days INT,

    sla_breached BOOLEAN,

    escalated_to_ombudsman BOOLEAN,

    customer_satisfaction INT,

    sentiment VARCHAR(20),

    transaction_amount NUMERIC(12,2),

    compensation_paid NUMERIC(12,2),

    channel VARCHAR(50),

    complaint_text TEXT,

    customer_age INT,

    gender VARCHAR(20),

    occupation VARCHAR(50),

    income_group VARCHAR(30),

    account_type VARCHAR(30),

    state VARCHAR(50),

    city VARCHAR(50),

    bank VARCHAR(100),

    bank_type VARCHAR(50),

    category VARCHAR(100),

    subcategory VARCHAR(100),

    policy_area VARCHAR(100)

);