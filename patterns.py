tri = int(input("Enter the number of rows for the triangle: "))

for i in range(tri):
    for j in range(i + 1):
        print("* ", end="")
    print()