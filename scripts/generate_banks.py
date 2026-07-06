from pathlib import Path
import pandas as pd

OUTPUT_DIR = Path("data/raw")
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

banks = [

    ("B001", "State Bank of India", "Public Sector"),
    ("B002", "Punjab National Bank", "Public Sector"),
    ("B003", "Bank of Baroda", "Public Sector"),
    ("B004", "Canara Bank", "Public Sector"),
    ("B005", "Union Bank of India", "Public Sector"),

    ("B006", "HDFC Bank", "Private Sector"),
    ("B007", "ICICI Bank", "Private Sector"),
    ("B008", "Axis Bank", "Private Sector"),
    ("B009", "Kotak Mahindra Bank", "Private Sector"),
    ("B010", "IndusInd Bank", "Private Sector"),
    ("B011", "Yes Bank", "Private Sector"),
    ("B012", "IDFC FIRST Bank", "Private Sector"),

    ("B013", "AU Small Finance Bank", "Small Finance Bank"),
    ("B014", "Bandhan Bank", "Small Finance Bank")
]

df = pd.DataFrame(
    banks,
    columns=[
        "bank_id",
        "bank_name",
        "bank_type"
    ]
)

df.to_csv(
    OUTPUT_DIR / "banks.csv",
    index=False
)

print("banks.csv created successfully.")