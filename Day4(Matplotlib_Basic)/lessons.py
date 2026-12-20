import pandas as pd
import matplotlib.pyplot as plt
#--------------------------Reading and Exploring the dataset--------------------------
df = pd.read_csv("Day4(Matplotlib_Basic)/motor_visualization.csv")
print(df)
# df["timestamp"] = pd.to_datetime(df["timestamp"])
# print(df)
# print(df.columns)
# print(df.describe())

#--------------------------Plotting a line graph--------------------------
# To plot a time against the temperature using a line graph 
# Given the graph the size at which it would occupy  on the screen 
# plt.figure(figsize=(10, 5))

# Set the title of the graph and the x and y axis labels
# plt.title("Plotting a graph of temperature against the time")

# Plot the temperature against the time using a line graph with markers at each data point
# plt.plot(df["timestamp"], df["temperature"], marker="o")

# Set the x and y axis labels, legend, grid, and layout of the graph
# plt.xlabel("Time")
# plt.ylabel("Temperature")

# Settig the legend of the graph to show what the line represents
# plt.legend(["Temperature"])

# Set the grid and layout of the graph
# plt.grid(True)

# Set the layout of the graph to be tight so that the labels and titles do not overlap
# plt.tight_layout()

# Show the graph on the screen
# plt.show()

#--------------------------Plotting a two graphs together--------------------------
# Create a figure (the entire plotting area) and the first set of axes.
# figsize controls the width and height of the graph.
# fig, ax1 = plt.subplots(figsize=(10, 5))

# Plot temperature against timestamp.
# timestamp represents the X-axis, while temperature represents the Y-axis.
# ax1.plot(df["timestamp"], df["temperature"], label="Temperature", marker="o", color="red")

# # Give the X-axis a label.
# ax1.set_xlabel("Time")

# # Give the first Y-axis a label.
# ax1.set_ylabel("Temperature")

# # Create a second Y-axis that shares the same X-axis as the first graph.
# ax2 = ax1.twinx()

# # Plot vibration against timestamp using the second Y-axis.
# ax2.plot(df["timestamp"], df["vibration"], label="Vibration", marker="o", color="green")

# # Give the second Y-axis a label.
# ax2.set_ylabel("Vibration (mm/s)")

# plt.grid(True)

# # Give the entire graph a title.
# plt.title("Motor Temperature and Vibration")

# # Display the completed graph.
# plt.show()

#--------------------------Plotting a histrogram graph--------------------------
# plt.figure(figsize=(10, 5))
# plt.title("Temperature Distribution")
# plt.hist(df["temperature"], bins=20)
# plt.xlabel("Time")
# plt.ylabel("Temperature")
# plt.legend("Temp")
# plt.show()

#--------------------------Plotting a scatter plot--------------------------
plt.figure(figsize=(8,5))
plt.title("Scatter plot of temperature and vibration")
plt.scatter(df["temperature"], df["vibration"])
plt.xlabel("Temperature")
plt.ylabel("Vibration")
plt.legend()
plt.show()
