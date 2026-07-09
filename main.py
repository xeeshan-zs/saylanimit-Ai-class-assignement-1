from pathlib import Path

import pandas as pd


def load_dataset() -> pd.DataFrame:
	candidates = [Path("ecommerce_sales.csv"), Path("Amazon Sale Report.csv")]
	for csv_path in candidates:
		if csv_path.exists():
			return pd.read_csv(csv_path)
	raise FileNotFoundError("No find ecommerce_sales.csv or Amazon Sale Report.csv")


df = load_dataset()
print(df.head(7))
print(df.tail(10))
print(df.sample(5, random_state=42))
print(df.shape)
df.info()
print(df.describe())
if "Category" in df.columns and "Total_Spent" in df.columns:
	vip_tech_club = df[(df["Category"] == "Electronics") & (df["Total_Spent"] > 1000)]
	print(vip_tech_club)
else:
	print("No have 'Category' or 'Total_Spent'. Can no do big filter.")

if "Shipping_Region" in df.columns and "Order_Priority" in df.columns:
	regional_clearance = df[(df["Shipping_Region"] == "North") | (df["Order_Priority"] == "Urgent")]
	print(regional_clearance)
else:
	print("No have 'Shipping_Region' or 'Order_Priority'. Cave no sort this.")

print(df.isna().sum())

if "Customer_Phone" in df.columns:
	compromised_rows = df[df["Customer_Phone"].isna()]
	print(compromised_rows)
else:
	print("No have 'Customer_Phone'. No find broken row.")

if "Discount_Percentage" in df.columns:
	df["Discount_Percentage"] = df["Discount_Percentage"].fillna(0)
	print(df["Discount_Percentage"])
else:
	print("No have 'Discount_Percentage'. No fill with zero.")
