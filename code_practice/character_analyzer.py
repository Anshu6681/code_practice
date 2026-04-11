text = input("Enter a string: ")

alphabets = 0
digits = 0
special = 0

for ch in text:
    if ('A' <= ch <= 'Z') or ('a' <= ch <= 'Z'):
        alphabets += 1
    elif '0' <= ch <= '9':
        digits += 1
    else:
        special += 1

        print("Alphabets:",alphabets)
        print("Digit:",digits)
        print("Special Characters:",special)
        