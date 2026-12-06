n = int(input("Enter a whole number: "))

while n > 0:
    digit = n % 10
    n = n // 10
    print(digit, end="")
