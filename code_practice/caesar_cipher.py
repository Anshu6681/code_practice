message = input(" Enter message: ")
shift = 3
encrypted = ""

for ch in message:
    if ch.isalpha():
        if ch.islower():
            encrypted += chr((ord(ch) - 97 + shift) % 26 + 97)
        else:
            encrypted += chr((ord(ch) - 65 + shift) % 26 +65)
    else:
     encrypted += ch

print("Encrypted message:",encrypted)