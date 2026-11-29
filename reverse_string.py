string1 = input("Enter a word: ")

#initializing string 2
string2 = ""
for x in string1:
    string2 = x + string2

print("Reversed word: ", string2)