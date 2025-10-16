
#project-3a

# Author: Gabriel Venegas
# GitHub username: GVenegas1
# Date: 10/18/2025
# Description: Finding the min and max of the integers that the user inputs.


# Asking how many integers the user wants to enter
count = int(input("How many integers would you like to enter?\n"))

print("Please enter", count, "integers.")

#Finding the min and max of the integers input
num = int( input ())
min = num
max = num

#loop for the remaining numbers
for i in range ( 1, count):
    num = int (input ())
    if num < min :
        min = num
    if num > max :
        max = num

#Results
print("min:", min )
print("max:", max )