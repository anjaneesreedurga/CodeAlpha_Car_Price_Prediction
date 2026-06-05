import pandas as pd

df = pd.read_csv("car_data.csv")

# Create Age column
df["Age"] = 2026 - df["Year"]

print(df[["Year", "Age"]].head())

# Save updated dataset
df.to_csv("car_data_updated.csv", index=False)

print("New dataset saved successfully!")