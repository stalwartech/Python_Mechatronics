# Day 1  exercise: Read temperature readings from a CSV file and find the minimum value

import csv

# Store the temperature readings in an array 
temperature = []

# Read the CSV file 
with open("./industrial-motor-vibration-and-temperature-failure-telemetry-v1-csv-motors.csv", "r") as file: #Open the document as file
    reader = csv.DictReader(file) # Reads CSV rows using column names.

    for row in reader:
        temp = float(row["rated_kw"]) #Read the column rated_kw from the csv file only
        temperature.append(temp) #From the interation always append the value of the rated_kw

# Perform Calculations 
print(min(temperature)) #minimum value of the temperature readings
print(max(temperature)) #maximum value of the temperature readings
print(sum(temperature)/len(temperature)) #average value of the temperature readings
# print(temperature)