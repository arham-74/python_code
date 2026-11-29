n = int(input("Enter a whole number: "))

#Initialize sum
sum = 0

#range(start, stop, step)
#loop(initialize, check(break), increament)
for i in range(1, n+1, 1):
    sum += i

#printing the sum
print("Sum: ", sum)