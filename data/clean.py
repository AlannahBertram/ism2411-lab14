#1. Filling in missing data feels the most ambiguous because I'm not always sure what value to use. I would want to know why the data is missing before deciding what to put there.
#2.  I would make sure my comments explain why I made a change, not just what I did. This way someone else reading my code would understand why I made those decisions.
#3.  The biggest thing I noticed after using describe() was that some values were much higher or lower than I expected. It helped me notice things about the data that I didn't see when I first loaded it.
# Exercise 1
import pandas as pd

# Load the messy sales data
df = pd.read_csv("data/messy_sales.csv")

# Inspect the dataset
print(df.info())

# Count missing values in each column
print(df.isnull().sum())

# Exercise 2
# Standardize column names
df.columns = df.columns.str.strip().str.lower().str.replace(' ', '_')

print(df.columns.tolist())

# Exercise 3
# Print original shape 
print("Shape before cleaning:", df.shape)
# Drop rows with missing values
df = df.dropna(subset=["order_id", "order_date"])
# Fill missing numeric values with the column mean
df["quantity_sold"] = df["quantity_sold"].fillna(df["quantity_sold"].mean())
# Print shape after dropping rows
print("Shape after cleaning:", df.shape)
# Check remaining missing values 
print(df.isnull().sum())

#Exercise 4

# Convert order_date to datetime
df["order_date"] = pd.to_datetime(df["order_date"], errors="coerce")
print("Invalid dates:", df["order_date"].isna().sum())

# Clean unit_price by removing dollar signs and commas
df["unit_price"] = (
    df["unit_price"]
    .astype(str)
    .str.replace("$", "", regex=False)
    .str.replace(",", "", regex=False)
)

df["unit_price"] = df["unit_price"].astype(float)

# Convert quantity_sold to integer
df["quantity_sold"] = df["quantity_sold"].astype(int)
# Calculate revenue 
df["revenue"] = (
    df["unit_price"] * df["quantity_sold"]
).round(2)
# Check data types
print(df.dtypes)

# Exercise 5
# Count duplicate rows
print("Duplicate rows:", df.duplicated().sum())

# Remove duplicate rows
df = df.drop_duplicates()
# Print updated shape
print("Shape after removing duplicates:", df.shape)

#Exercise 6

print(df.describe())

# Suspicious statistics:
#1 A negative revenue is suspicious because revenue should not be negative. This could indicate an error in the data entry or calculation.
#2 A very high maximum quantity_sold is suspicious because it may indicate an outlier or a data entry error. It is important to investigate the context of this value to determine if it is valid or not.

df = df[df["quantity_sold"] != 9999]

print("Shape after removing quantity_sold = 9999:", df.shape)
print()

#Exercise 7

df.to_csv("data/clean_sales.csv", index=False)

# Reload the CSV without parsing dates
df_check = pd.read_csv("data/clean_sales.csv")

print(df_check.info())

# Reload the CSV with order_date parsed as a datetime
df_check = pd.read_csv(
    "data/clean_sales.csv",
    parse_dates=["order_date"]
)
print(df_check.info())