import pandas as pd 

df = pd.read_csv("./dummyTemp.csv") # Read the csv file using pandas

# This is to inspect the data and understand the structure of the dataframe
# print(df.head()) # This prints the first 5 rows of the dataframe
# print(df.tail()) # This prints the last 5 rows of the dataframe
# print(df.describe()) # This prints the statistical summary of the dataframe such as the min, max, mean, std, and quartiles of the numerical columns
# print(df.info()) # This prints the information about the dataframe such as the number of rows, columns, data types, and memory usage
# print(df.isnull().sum()) # This prints the number of missing values in each column of the dataframe

# Finding the missing values in the dataframe 
# print(df[df["temperature"].isnull()]) # This prints the rows of the dataframe where the temperature column has missing values
# print(df["temperature"].isnull()) # This prints a boolean series indicating whether each value in the temperature column is null or not. i.e true or false

# Filter records of a data 
print(df[df["temperature"] > 40]) # This prints the rows of the dataframe where the temperature column has values greater than 25

# Group data by a column and calculate the mean of another column
# print(df.groupby("rpm")["temperature"].mean()) # This groups the dataframe by the rpm column and calculates the mean of the temperature column for each group

# Resample the data by a time interval and calculate the mean of another column
hourly = df["temperature"].resample("1H").mean() # This resamples the dataframe by 1 hour and calculates the mean of the numerical columns for each hour
print(hourly) # This prints the resampled dataframe

# print(pd.Series(df["temperature"])) #This read only the column temperature of the dataframe and print it as a series

# print(pd.DataFrame(df[["timestamp","temperature", "rpm"]])) # This print/reads the column temperature of the dataframe and print it as a dataframe

