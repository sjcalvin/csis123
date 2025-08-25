# Chapter 1 Example 1 Program
# Write a program to multiply a given number by 2.
# Author: Skylar Calvin
# MCCKC - Lonview CSIS Department.
# Date: 08/25/2025

# Create a boolean variable to control the while loop.
stop_variable = False

# Loop is infinite as long as stop_variable is False.
while stop_variable == False:

    # Attempt to take a number.
    try:

        # Convert the input to an integer data type.
        number = int(input('Please enter a number: '))

    # If the input cannot be converted to an integer...
    except:

        # Let them know about it.
        print("You haven't entered a number. Please try again..." )

        # And, try again.
        continue

    # Perform the doubling calculation.
    number_doubled = number * 2

    # Print the result to the console.
    print(f'{number} times two is {number_doubled}')

    # Switch the stop variable to True to stop the loop.
    stop_variable = True