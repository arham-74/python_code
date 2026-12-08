n = int(input("Enter the number of rows for the Floyd's triangle: "))
number = 1

for i in range(1, n + 1):
    for j in range(1, i + 1):
        print(number, " ",end="")
        number += 1
    print()