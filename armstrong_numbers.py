# User input
num = int(input("Enter a number: "))

# Initialize sum
sum = 0

# Find the sum of the cube of each digit:
# Iterations:
# 1. temp = 153    sum = 0 + 3**3
# 2. temp = 15     sum = 0 + 3**3 + 5**3
# 3. temp = 1      sum = 0 + 3**3 + 5**3 + 1**3
temp = num

while temp > 0:
    digit= temp%10
    sum += digit**3
    temp = temp//10

#Displaying
if num == sum:
    print("It is an Armstrong number")
else:
    print("It is not an Armstrong number")