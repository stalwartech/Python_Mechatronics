# Statistics and Anomaly Detection Lessons
# Mean is used for the average of a dataset, while median is the middle value when the data is sorted. Standard deviation measures the amount of variation or dispersion in a dataset. Anomalies are data points that deviate significantly from the rest of the data, which can indicate errors or unusual events.

import pandas as pd 

df = pd.read_csv("Day5(Statistics_Anomaly_Detection)/motor_visualization.csv")

# Calculate the mean temperature
print(df["temperature"].mean())

# Calculate the median temperature
print(df["temperature"].median())

# Calculate the standard deviation of temperature
print(df["temperature"].std())

# Calculating the Variance: This measures how far measurements are spread out around the mean. A high variance indicates that the data points are very spread out from the mean, and from each other; a low variance indicates the opposite.
print(df["temperature"].var())

print(df["temperature"].var(ddof=0)) #Populated Variance 

print(df["temperature"].var(ddof=1)) # Sample Variance 

print(df["temperature"].quantile(0.25)) # 25th percentile

print(df["temperature"].quantile(0.50)) # 50th percentile

print(df["temperature"].quantile(0.75)) # 75th percentile

print(df["temperature"].quantile(0.95)) # 95th percentile
# NOtes:
