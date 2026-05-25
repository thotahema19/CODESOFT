import random

lowercase = "abcdefghijklmnopqrstuvwxyz"
uppercase = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
numbers = "0123456789"
special = "!@#$%^&*()"

length = int(input("Enter password length: "))

print("Select Complexity (Choose Number):")
print("1. Low")
print("2. Medium")
print("3. High")

choice = input("Enter choice: ")

if choice == "1":
    chars = lowercase

elif choice == "2":
    chars = lowercase + uppercase + numbers

elif choice == "3":
    chars = lowercase + uppercase + numbers + special

else:
    print("Invalid choice")
    exit()

password = ""

for i in range(length):
    password += random.choice(chars)

print("Generated Password:", password)