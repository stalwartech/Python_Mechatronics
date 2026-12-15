import numpy as np
import matplotlib.pyplot as plt
# Import the csv file  and read the xyz of the accelerometer and gyroscope reading from the csv 
raw = np.genfromtxt("./accelerometer.csv", delimiter=",", names=True) 

# Convert the data into 2D array 
data_array = np.column_stack((raw["x"], raw["y"], raw["z"])) # This reads the value I have specfieid which is the x,y,z of the csv

# Define the axis name 
axes = ["X", "Y", "Z"] # This is the name of the axis

# Calculate the satistics for each axis
mean = np.mean(data_array, axis=0) # Calculate the mean of each axis
std_dev = np.std(data_array, axis=0) # Calculate the standard deviation of each axis
min_val = np.min(data_array, axis=0) # Calculate the minimum value of each axis
max_val = np.max(data_array, axis=0) # Calculate the maximum value of each axis

print("Mean:", mean)
print("Standard Deviation:", std_dev)
print("Minimum Value:", min_val)
print("Maximum Value:", max_val)


# Plot the data using matplotlib
for i, axis in enumerate(axes): #enumerate is used to get the index and the value of the axis
    plt.figure(figsize=(10, 4))
    plt.plot(data_array[:, i], label=f"{axis}-axis") # This means print all  columns of column i of the data_array and label it with the axis name
    plt.title(f"{axis}-axis Accelerometer Data") # This shows the title of tyhe  graph
    plt.xlabel("Sample Index") # This shows the x label of the graph 
    plt.ylabel("Acceleration (m/s²)") # This shows the y label of the graph 
    plt.legend() 
    plt.grid(True)
    plt.tight_layout()
    plt.show()

