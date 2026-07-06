# Banking Complaint Analytics

## Project Overview

This project analyzes banking customer complaints using Python, PostgreSQL, SQL, and Power BI. The objective is to generate business insights from banking complaints, identify complaint trends, monitor resolution performance, and create an interactive dashboard for decision-making.

---

## Tech Stack

- Python 3.11
- PostgreSQL
- SQLAlchemy
- Pandas
- Power BI Desktop
- SQL

---

## Project Structure

```
Banking_Complaint_Analytics/
│
├── analytics/
├── config/
├── dashboard/
├── data/
│   └── synthetic/
│       └── banking_complaints.csv
│
├── database/
│   ├── analytics.sql
│   └── load_data.py
│
├── sql/
│   ├── schema.sql
│   ├── queries.sql
│   └── views.sql
│
├── reports/
├── services/
├── models/
├── utils/
│
├── Banking_Complaint_Analytics.pbix
├── Banking_Complaint_Analytics_Dashboard.pdf
├── requirements.txt
└── README.md
```

---

## Features

- Synthetic banking complaint dataset
- PostgreSQL database integration
- SQL analytical queries
- Complaint trend analysis
- Resolution time analysis
- Category-wise complaint distribution
- State-wise complaint analysis
- Bank-wise complaint analysis
- Interactive Power BI dashboard

---

## Dashboard KPIs

- Total Complaints
- Average Resolution Days
- Complaint Status Distribution
- Complaints by Category
- Complaints by State
- Top Banks by Complaints
- Monthly Complaint Trend
- Priority Distribution

---

## Database Setup

Create the database:

```sql
CREATE DATABASE banking_analytics;
```

Run:

- schema.sql
- analytics.sql
- queries.sql

Load data:

```bash
python database/load_data.py
```

---

## Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Power BI Dashboard

Open:

```
Banking_Complaint_Analytics.pbix
```

The dashboard includes:

- KPI Cards
- Pie Charts
- Bar Charts
- Line Charts
- Interactive Filters

---

## Dataset

Synthetic banking complaint dataset containing 50,000 complaint records with fields including:

- Complaint ID
- Complaint Date
- Status
- Priority
- Resolution Days
- Complaint Category
- State
- Bank
- Customer Information

---

## Author

Tarunima Sinha