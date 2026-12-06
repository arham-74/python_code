string = input("Enter a string: ")
letter = input("Enter a letter to check for repetition: ")

i = 0
count = 0
while i < len(string):
    if string[i] == letter:
        count += 1
    i += 1

print("The letter", letter, " appears ", count, " times in the string.")