import pandas as pd

# 1. Read the CSV
df = pd.read_csv("data/machine_log.csv")

# 2. Convert timestamp to datetime
df["timestamp"] = pd.to_datetime(df["timestamp"])

# 3. Check that the units are supported
df["unit"] = df["unit"].str.upper()

if not df["unit"].isin(["C", "F"]).all():
    raise ValueError("Unsupported temperature unit found.")

# 4. Convert every temperature to Celsius
df["temperature_c"] = df["temperature"]

fahrenheit = df["unit"] == "F"

df.loc[fahrenheit, "temperature_c"] = (
    df.loc[fahrenheit, "temperature"] - 32
) * 5 / 9

# 5. Record data-quality information
missing_before = df["temperature_c"].isna().sum()
duplicates_before = df.duplicated(
    subset=["timestamp"]
).sum()

# 6. Combine records with duplicate timestamps
df = (
    df.groupby("timestamp", as_index=False)
    .agg({
        "temperature_c": "mean",
        "rpm": "mean"
    })
)

# 7. Sort by timestamp
df = df.sort_values("timestamp")

# 8. Interpolate short missing temperature gaps
df = df.set_index("timestamp")

df["temperature_c"] = df["temperature_c"].interpolate(
    method="time",
    limit=1
)

# 9. Save the cleaned dataset
df.to_csv("data/cleaned_machine_log.csv")

# 10. Print the data-quality report
print("DATA QUALITY REPORT")
print("-------------------")
print("Missing temperatures before:", missing_before)
print("Duplicate timestamps before:", duplicates_before)
print("Missing temperatures after:", df["temperature_c"].isna().sum())

print("\nCLEANED DATA")
print(df)

print("\nAverage temperature:", df["temperature_c"].mean())
print("Maximum temperature:", df["temperature_c"].max())