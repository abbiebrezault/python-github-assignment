# Study Time Tracker Program
# This program asks the user how many hours they studied today,
# converts the input into a number, calculates projected weekly hours,
# and displays the result. Includes basic error handling.

print("Welcome to my Python program!")

# Ask the user for input
hours = input("How many hours did you study today? ")

# Attempt to convert input to a float
try:
    hours = float(hours)
except ValueError:
    print("Please enter a valid number.")
    exit()

# Perform calculation
weekly_hours = hours * 7

# Display results
print(f"You are on track to study {weekly_hours} hours this week.")