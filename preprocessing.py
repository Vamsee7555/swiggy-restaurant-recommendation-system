import pandas as pd

print("Loading dataset...")

df = pd.read_csv("Data/swiggy.csv")

# Remove duplicates
df = df.drop_duplicates()

# Remove missing values
df = df.dropna(subset=["name", "city", "cuisine", "rating", "cost"])

# Convert rating
df["rating"] = pd.to_numeric(df["rating"], errors="coerce")

# Clean cost column
df["cost"] = (
    df["cost"]
    .astype(str)
    .str.replace(",", "", regex=False)
    .str.extract(r"(\d+)")
)

df["cost"] = pd.to_numeric(df["cost"], errors="coerce")

df = df.dropna(subset=["rating", "cost"])

df["rating"] = df["rating"].astype(float)
df["cost"] = df["cost"].astype(int)

# Reset index
df = df.reset_index(drop=True)

# Save cleaned data
df.to_csv("Data/cleaned_data.csv", index=False)

print("Cleaned data saved!")
print("Rows:", len(df))
print("Columns:", len(df.columns))