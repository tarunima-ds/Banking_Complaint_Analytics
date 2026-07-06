from pathlib import Path
import pandas as pd

OUTPUT_DIR = Path("data/raw")
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

categories = [

    ("C001","UPI","Failed Transaction","Digital Payments"),
    ("C002","UPI","Amount Debited Not Credited","Digital Payments"),
    ("C003","ATM","Cash Not Dispensed","Cash Services"),
    ("C004","ATM","Card Stuck","Cash Services"),
    ("C005","Credit Card","Unauthorized Transaction","Consumer Protection"),
    ("C006","Credit Card","Annual Charges","Consumer Protection"),
    ("C007","Debit Card","Card Blocked","Consumer Protection"),
    ("C008","Internet Banking","Login Issue","Digital Banking"),
    ("C009","Internet Banking","Fund Transfer Failed","Digital Banking"),
    ("C010","Mobile Banking","Application Crash","Digital Banking"),
    ("C011","Mobile Banking","Login Failure","Digital Banking"),
    ("C012","Personal Loan","EMI Issue","Credit"),
    ("C013","Home Loan","Interest Rate","Credit"),
    ("C014","Vehicle Loan","Loan Closure","Credit"),
    ("C015","KYC","Account Frozen","Financial Inclusion"),
    ("C016","Savings Account","Unauthorized Charges","Consumer Protection"),
    ("C017","Current Account","Account Closure","Banking Services"),
    ("C018","Cheque","Cheque Bounce","Payments"),
    ("C019","NEFT","Transaction Delay","Payments"),
    ("C020","RTGS","Transfer Failed","Payments"),
    ("C021","IMPS","Transfer Pending","Payments"),
    ("C022","Fraud","Phishing","Cyber Security"),
    ("C023","Fraud","Identity Theft","Cyber Security"),
    ("C024","Insurance","Claim Delay","Insurance"),
    ("C025","Customer Service","Poor Service","Customer Experience")
]

df = pd.DataFrame(
    categories,
    columns=[
        "category_id",
        "category",
        "subcategory",
        "policy_area"
    ]
)

df.to_csv(
    OUTPUT_DIR / "complaint_categories.csv",
    index=False
)

print("complaint_categories.csv created successfully.")