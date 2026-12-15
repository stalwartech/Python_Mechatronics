# Variables
motor_speed = 100 # The motor speed is a variable integer value of 100
is_motor_running = True # The motor is running and is a boolean value of True
motor_name = "Industrial Motor" # The motor name is a string value of "Industrial Motor"
motor_temperature = 75.5 # The motor temperature is a float value of 75.5
motor_readings = [75.5, 76.0, 74.8, 75.2] # The motor readings is a list of float values

# Functions 
def calculate_average_temperature(readings):
    total = sum(readings) # Calculate the total of the readings
    average = total / len(readings) # Calculate the average by dividing the total by the number of readings
    return average # Return the average value

print(calculate_average_temperature(motor_readings)) # Call the function and print the average temperature

# Control Structures
if is_motor_running: # Check if the motor is running
    print(f"The {motor_name} is running at {motor_speed} RPM.") # Print the motor name and speed    
else: # If the motor is not running
    print(f"The {motor_name} is not running.") # Print that the motor is not running

# Loops
for reading in motor_readings: # Iterate through the motor readings
    print(f"Motor temperature reading: {reading}°F") # Print each motor temperature reading
    