# What exactly are you expected to solve?
# You need to produce answers to these questions:
# 1. What is the average temperature during normal operation?
# 2. What is the average temperature during abnormal operation?
# 3. What is the median temperature for both conditions?
# 4. What is the standard deviation for each feature?
# 5. Which feature changes most between the two conditions?
# 6. Does the 120°C measurement distort the mean?
# 7. What threshold could be used to flag unusual temperature?
# 8. What evidence supports your proposed threshold?

# Solution:
import pandas as pd 
df = pd.read_csv("Day5(Statistics_Anomaly_Detection)/motor_practice.csv")

# First I will inspect my data before filtering
# print(df.head()) # This is to print the first five of  the data 
# print(df.tail()) # This is to print the last five of the data
df["timestamp"] = pd.to_datetime(df["timestamp"]) # This is to convert the timestamp column to a datetime object

# Creating my reusable variables 
normal_behaviour = df[df["condition"] == "normal"]
abnormal_behaviour = df[df["condition"] == "abnormal"]

# The mean of the normal temperature 
print(f"Normal temperature mean is {normal_behaviour['temperature'].mean()}")

# The mean of the abnormal temperature 
print(f"Abnormal Temperature mean is: {abnormal_behaviour['temperature'].mean()}")

# The median temperature of both condition 
print(f"The median normal temperature is {normal_behaviour['temperature'].median()}")
print(f"The median abnormal temperature is {abnormal_behaviour['temperature'].median()}")

# The standard deviation of each feature is 
for feature in ["temperature", "vibration", "current"]:
    print(
        f"The standard deviation of {feature} is "
        f"{df[feature].std():.3f}"
    )

# Which feature changes most between normal and abnormal operation?
feature_means = df.groupby("condition")[["temperature", "vibration", "current"]].mean()
mean_differences = (feature_means.loc["abnormal"] - feature_means.loc["normal"]).abs()
largest_absolute_change = mean_differences.idxmax()
relative_changes = (
    mean_differences
    / feature_means.loc["normal"].abs()
    * 100
)
largest_relative_change = relative_changes.idxmax()

print("\nMean values for each feature:")
print(feature_means)
print(f"The feature with the largest absolute mean change is {largest_absolute_change}.")
print(
    f"The feature with the largest relative mean change is "
    f"{largest_relative_change} ({relative_changes.loc[largest_relative_change]:.1f}%)."
)

# Does the 120°C measurement distort the abnormal mean?
with_extreme = abnormal_behaviour["temperature"]
without_extreme = with_extreme[with_extreme != 120]

print(f"\nAbnormal temperature mean including 120°C: {with_extreme.mean():.2f}")
print(f"Abnormal temperature mean excluding 120°C: {without_extreme.mean():.2f}")
print(f"Abnormal temperature median including 120°C: {with_extreme.median():.2f}")
print(f"Abnormal temperature median excluding 120°C: {without_extreme.median():.2f}")

# A threshold is proposed from the normal mean and two sample standard deviations.
normal_temperature = normal_behaviour["temperature"]
temperature_threshold = normal_temperature.mean() + 2 * normal_temperature.std()
print(f"\nProposed temperature threshold: {temperature_threshold:.2f}°C")

# Evidence: compare normal and abnormal ranges and counts above the threshold.
normal_above_threshold = (normal_temperature > temperature_threshold).sum()
abnormal_above_threshold = (
    abnormal_behaviour["temperature"] > temperature_threshold
).sum()

print(f"Normal temperature range: {normal_temperature.min()}-{normal_temperature.max()}°C")
print(
    f"Abnormal temperature range: "
    f"{abnormal_behaviour['temperature'].min()}-{abnormal_behaviour['temperature'].max()}°C"
)
print(
    f"Readings above the threshold: "
    f"{normal_above_threshold}/{len(normal_temperature)} normal, "
    f"{abnormal_above_threshold}/{len(abnormal_behaviour)} abnormal"
)
