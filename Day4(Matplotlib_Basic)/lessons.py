import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("Day4(Matplotlib_Basic)/motor_visualization.csv")
print(df)
df["timestamp"] = pd.to_datetime(df["timestamp"])
# print(df)
# print(df.columns)
# print(df.describe())