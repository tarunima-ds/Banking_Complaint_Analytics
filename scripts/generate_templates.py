from pathlib import Path
import pandas as pd

OUTPUT_DIR = Path("data/raw")
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

templates = [

("UPI","The amount was debited from my account but not credited to the beneficiary."),
("UPI","UPI transaction failed while the money was deducted."),
("UPI","My UPI payment is showing pending for more than 24 hours."),

("ATM","The ATM debited my account but did not dispense cash."),
("ATM","The ATM machine retained my debit card."),
("ATM","Cash withdrawal failed due to machine malfunction."),

("Credit Card","An unauthorized transaction appeared on my credit card."),
("Credit Card","Annual charges were applied without prior notification."),
("Credit Card","Credit limit was reduced unexpectedly."),

("Internet Banking","Unable to login to internet banking."),
("Internet Banking","Fund transfer failed during NEFT transaction."),
("Internet Banking","OTP was not received for online banking."),

("Mobile Banking","The mobile banking app crashes frequently."),
("Mobile Banking","Unable to register mobile banking."),
("Mobile Banking","Bill payment failed although money was debited."),

("Loan","My EMI has been debited twice."),
("Loan","Loan closure certificate has not been issued."),
("Loan","Incorrect interest rate has been charged."),

("Fraud","Someone performed an unauthorized transaction from my account."),
("Fraud","I received a phishing message pretending to be my bank."),
("Fraud","My account was compromised without my knowledge."),

("KYC","My account has been frozen despite submitting KYC documents."),
("KYC","KYC verification is pending for several weeks."),

("Customer Service","The branch staff did not resolve my complaint."),
("Customer Service","Customer care did not respond to my grievance.")
]

df = pd.DataFrame(
    templates,
    columns=[
        "category",
        "template"
    ]
)

df.to_csv(
    OUTPUT_DIR / "complaint_templates.csv",
    index=False
)

print("complaint_templates.csv created successfully.")