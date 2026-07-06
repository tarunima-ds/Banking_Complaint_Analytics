from sqlalchemy import create_engine
import pandas as pd

# Change this password
PASSWORD = "admin123"

engine = create_engine(
    f"postgresql://postgres:{PASSWORD}@localhost:5432/banking_analytics"
)

print("Reading CSV...")

df = pd.read_csv(
    "data/synthetic/banking_complaints.csv"
)

print(df.shape)

print("Uploading to PostgreSQL...")

df.to_sql(

    "complaints",

    engine,

    if_exists="replace",

    index=False,

    method="multi",

    chunksize=1000

)

print("\nData Loaded Successfully!")