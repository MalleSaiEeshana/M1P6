ch = input("Enter a single character: ")
if len(ch) != 1:
    print("Please enter only one character.")
else:
    ascii_value = ord(ch)
    print("ASCII value is:", ascii_value)

    if 'A' <= ch <= 'Z':
        print("It is an Uppercase Alphabet.")
    elif 'a' <= ch <= 'z':
        print("It is a Lowercase Alphabet.")
    elif '0' <= ch <= '9':
        print("It is a Digit.")
    else:
        print("It is a Special Character.")