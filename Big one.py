import pandas as pd
import numpy as np
rng = np.random.default_rng(42)
data = {
    "customer_name": ["Alice", "BOB", "charlie", "ALICE", "David", None, "bob", "Emma", "david", None],
    "age": [25, 30, None, 25, 45, 22, 30, None, 45, 28],
    "email": ["alice@gmail.com", "bob@gmail.com", "charlie@gmail.com",
               "alice@gmail.com", "david@gmail.com", "unknown@gmail.com",
               "bob@gmail.com", "emma@gmail.com", "david@gmail.com", None],
    "purchase_amount": [250, 180, 320, 250, None, 90, 180, 410, None, 150],
    "city": ["dhaka", "CHITTAGONG", "Sylhet", "Dhaka", "chittagong",
              "SYLHET", "Chittagong", "dhaka", "Chittagong", "sylhet"],
    "date": ["2024-01-15", "2024-02-20", "2024/03/10", "2024-01-15",
              "2024.04.05", "2024-05-12", "2024-02-20", "2024-06-18",
              "2024.04.05", None]
}
df = pd.DataFrame(data)
df.columns = df.columns.str.title()
df["Customer_Name"] = df["Customer_Name"].str.title()
df["City"] = df["City"].str.title()
df.columns = df.columns.str.replace("_"," ").str.title()
df.dropna(subset=["Customer Name"], inplace=True)
df["Age"] = df["Age"].fillna(df["Age"].median().round(2))
df["Purchase Amount"] = df["Purchase Amount"].fillna(df["Purchase Amount"].mean().round(2))
df = df.drop_duplicates()
df["Date"] = pd.to_datetime(df["Date"], format="mixed")
print(df.to_string())
df.to_csv("Data_Cleaning.csv", index=False)