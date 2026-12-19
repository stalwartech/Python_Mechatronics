import pandas as pd 

df = pd.read_csv("Day3(Pandas_Basics)/machineTest.csv") # Read from the CSV file 

#---------------------Exploring of the dataset---------------------

print(df.head()) # To print the first five head row
print(df.tail()) # To print the last five rows 
print(len(df.columns)) # To print the total number of column 
print(len(df)) # To print the total number of rows 
print(df.shape) # To print the shape of the dataframe in row x column format
for column in df.columns: # This is to print all the columns of my data 
    print(column)
print(df.info()) # Find the data type of every column 
print(df.isnull()) # Find the missing data of every column 
print((df[df["condition"] == "normal"]).value_counts())


#---------------------Prepare and clean the dataset---------------------
df["timestamp"] = pd.to_datetime(df["timestamp"])  # Convert timestamps to datetime objects
print(df["timestamp"])

# Fill missing temperature values with the previous valid value using forward fill.
df["temperature_c"] = df["temperature_c"].ffill()

# Investigate duplicate timestamps.
print(df["timestamp"].duplicated())

# Investigate missing temperature values.
print(df[df["temperature_c"].isna()])

# Sort the rows by the state column in ascending order.
df = df.sort_values(by="state", ascending=True)



#---------------------Analysis Motor Behaviour---------------------

# Calculate the overall average motor temperature.
avg_motor_temp = df["temperature_c"].mean()
print("Average motor temperature:", avg_motor_temp)

# Compare the mean and standard deviation of temperature for each condition.
temp_by_condition = df.groupby("condition")["temperature_c"].agg(["mean", "std"])
print("Temperature summary by condition:")
print(temp_by_condition)

# Find the maximum temperature recorded in each operating state.
max_temp_by_state = df.groupby("state")["temperature_c"].max()
print("Maximum temperature by operating state:")
print(max_temp_by_state)


#---------------------Investigate Abnormal Behaviour---------------------
vib_above = df[df["vibration_mm_s"]>2] # This shows every record where vibration exceed 2mm/s
print(vib_above)

vib_and_temp = df[(df["vibration_mm_s"]>5) & (df["temperature_c"]>45)] # This shows every record where vibration is greater than 5 and temperature is greater than 45
print(vib_and_temp)




