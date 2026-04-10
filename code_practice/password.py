import random

password_length = int(input("enter password length:"))

result = []

for i in range(password_length):
    choice = random.randint(1,3)

if choice == 1:
    char = chr(random.randint(65,90))

elif choice == 2:
  char = chr(random.randint(97,122))

else:
   char = chr(random.randint(48,57))

   result.append(char)

password = "".join(result)

print("Generate password:",password)
