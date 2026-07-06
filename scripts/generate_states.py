from pathlib import Path
import pandas as pd

OUTPUT_DIR = Path("data/raw")
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

states = [

("Andhra Pradesh","Amaravati"),
("Arunachal Pradesh","Itanagar"),
("Assam","Dispur"),
("Bihar","Patna"),
("Chhattisgarh","Raipur"),
("Goa","Panaji"),
("Gujarat","Gandhinagar"),
("Haryana","Chandigarh"),
("Himachal Pradesh","Shimla"),
("Jharkhand","Ranchi"),
("Karnataka","Bengaluru"),
("Kerala","Thiruvananthapuram"),
("Madhya Pradesh","Bhopal"),
("Maharashtra","Mumbai"),
("Manipur","Imphal"),
("Meghalaya","Shillong"),
("Mizoram","Aizawl"),
("Nagaland","Kohima"),
("Odisha","Bhubaneswar"),
("Punjab","Chandigarh"),
("Rajasthan","Jaipur"),
("Sikkim","Gangtok"),
("Tamil Nadu","Chennai"),
("Telangana","Hyderabad"),
("Tripura","Agartala"),
("Uttar Pradesh","Lucknow"),
("Uttarakhand","Dehradun"),
("West Bengal","Kolkata"),
("Delhi","New Delhi"),
("Jammu and Kashmir","Srinagar"),
("Ladakh","Leh"),
("Puducherry","Puducherry"),
("Chandigarh","Chandigarh"),
("Andaman and Nicobar Islands","Port Blair"),
("Lakshadweep","Kavaratti"),
("Dadra and Nagar Haveli and Daman and Diu","Daman")

]

df = pd.DataFrame(
    states,
    columns=[
        "state",
        "capital"
    ]
)

df.to_csv(
    OUTPUT_DIR / "states.csv",
    index=False
)

print("states.csv created successfully.")