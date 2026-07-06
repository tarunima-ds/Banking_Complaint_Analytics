from pathlib import Path
from datetime import datetime, timedelta
from faker import Faker

import pandas as pd
import numpy as np
import random


class ComplaintGenerator:
    """
    Generates realistic Indian Banking Complaint Dataset
    """

    def __init__(self, seed=42):

        random.seed(seed)
        np.random.seed(seed)
        Faker.seed(seed)

        self.fake = Faker("en_IN")

        self.raw_path = Path("data/raw")
        self.output_path = Path("data/synthetic")

        self.output_path.mkdir(
            parents=True,
            exist_ok=True
        )

        self.load_master_data()

        self.occupations = [
            "Salaried",
            "Business",
            "Student",
            "Government Employee",
            "Retired",
            "Farmer",
            "Professional",
            "Self-employed"
        ]

        self.income_groups = [
            "Low",
            "Lower Middle",
            "Middle",
            "Upper Middle",
            "High"
        ]

        self.account_types = [
            "Savings",
            "Current",
            "Salary",
            "Jan Dhan"
        ]

        self.channels = [
            "Branch",
            "Email",
            "Call Centre",
            "Mobile App",
            "Internet Banking",
            "RBI CMS Portal"
        ]

        self.priorities = [
            "Low",
            "Medium",
            "High"
        ]

        self.statuses = [
            "Resolved",
            "Pending",
            "Rejected"
        ]

        self.genders = [
            "Male",
            "Female"
        ]

    def load_master_data(self):

        self.banks = pd.read_csv(
            self.raw_path / "banks.csv"
        )

        self.states = pd.read_csv(
            self.raw_path / "states.csv"
        )

        self.categories = pd.read_csv(
            self.raw_path / "complaint_categories.csv"
        )

        self.templates = pd.read_csv(
            self.raw_path / "complaint_templates.csv"
        )

    def generate_customer(self):

        age = random.randint(18, 75)

        return {

            "customer_age": age,

            "gender": random.choice(
                self.genders
            ),

            "occupation": random.choice(
                self.occupations
            ),

            "income_group": random.choice(
                self.income_groups
            ),

            "account_type": random.choice(
                self.account_types
            )

        }

    def generate_location(self):

        state = self.states.sample(1).iloc[0]

        return {

            "state": state["state"],

            "city": state["capital"]

        }

    def generate_bank(self):

        bank = self.banks.sample(1).iloc[0]

        return {

            "bank": bank["bank_name"],

            "bank_type": bank["bank_type"]

        }

    def generate_category(self):

        row = self.categories.sample(1).iloc[0]

        return {

            "category": row["category"],

            "subcategory": row["subcategory"],

            "policy_area": row["policy_area"]

        }

    def generate_complaint_text(self, category):

        rows = self.templates[
            self.templates["category"] == category
        ]

        if len(rows) == 0:
            return "Customer reported an issue."

        return random.choice(
            rows["template"].tolist()
        )

    def generate_date(self):

        start = datetime(
            2021,
            1,
            1
        )

        end = datetime(
            2025,
            6,
            30
        )

        days = (end - start).days

        return start + timedelta(
            days=random.randint(
                0,
                days
            )
        )

    def generate_resolution_days(self, priority):

        if priority == "High":
            return random.randint(1, 5)

        if priority == "Medium":
            return random.randint(3, 12)

        return random.randint(7, 30)
    def generate_record(self, complaint_id):

        customer = self.generate_customer()

        location = self.generate_location()

        bank = self.generate_bank()

        category = self.generate_category()

        complaint_date = self.generate_date()

        priority = random.choices(
            self.priorities,
            weights=[45, 40, 15],
            k=1
        )[0]

        status = random.choices(
            self.statuses,
            weights=[75, 20, 5],
            k=1
        )[0]

        resolution_days = self.generate_resolution_days(
            priority
        )

        resolved_date = complaint_date + timedelta(
            days=resolution_days
        )

        complaint_text = self.generate_complaint_text(
            category["category"]
        )

        amount = round(
            random.uniform(
                500,
                500000
            ),
            2
        )

        compensation = 0

        if status == "Resolved":

            if random.random() < 0.18:

                compensation = round(

                    amount * random.uniform(
                        0.02,
                        0.30
                    ),

                    2

                )

        sla_days = 30

        sla_breached = resolution_days > sla_days

        escalation = random.random() < 0.08

        sentiment = random.choices(

            [

                "Negative",
                "Neutral",
                "Positive"

            ],

            weights=[65,25,10],

            k=1

        )[0]

        satisfaction = random.randint(1,5)

        if status == "Resolved":

            satisfaction = random.randint(3,5)

        elif status == "Rejected":

            satisfaction = random.randint(1,2)

        return {

            "complaint_id": complaint_id,

            "complaint_date": complaint_date.date(),

            "resolved_date": resolved_date.date(),

            "status": status,

            "priority": priority,

            "resolution_days": resolution_days,

            "sla_days": sla_days,

            "sla_breached": sla_breached,

            "escalated_to_ombudsman": escalation,

            "customer_satisfaction": satisfaction,

            "sentiment": sentiment,

            "transaction_amount": amount,

            "compensation_paid": compensation,

            "channel": random.choice(

                self.channels

            ),

            "complaint_text": complaint_text,

            **customer,

            **location,

            **bank,

            **category

        }
    def generate_dataset(self, n=50000):

        print("=" * 60)
        print("Generating Banking Complaint Dataset...")
        print("=" * 60)

        records = []

        for i in range(n):

            if (i + 1) % 5000 == 0:
                print(f"{i+1} complaints generated...")

            records.append(
                self.generate_record(i + 1)
            )

        df = pd.DataFrame(records)

        output_file = self.output_path / "banking_complaints.csv"

        df.to_csv(
            output_file,
            index=False
        )

        print("\nDataset Generated Successfully!")
        print("-" * 60)
        print(f"Rows     : {len(df):,}")
        print(f"Columns  : {len(df.columns)}")
        print(f"Location : {output_file}")
        print("-" * 60)

        return df
    
if __name__ == "__main__":
        print("Starting dataset generation...")
        generator = ComplaintGenerator()
        generator.generate_dataset(50000)
        print("Done!")