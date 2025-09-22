import random
import string

print("=== Password Generator ===")

length = int(input("Enter the desired password length: "))

print("\nChoose password strength:")
print("1. Easy   (Only Letters)")
print("2. Medium (Letters + Numbers)")
print("3. Strong (Letters + Numbers + Symbols)")

choice = input("Enter choice (1/2/3): ")

if choice == '1':
    characters = string.ascii_letters
elif choice == '2':
    characters = string.ascii_letters + string.digits
elif choice == '3':
    characters = string.ascii_letters + string.digits + string.punctuation
else:
    print("Invalid choice! Defaulting to Strong.")
    characters = string.ascii_letters + string.digits + string.punctuation

password=''.join(random.choice(characters) 
for _ in range(length))

print("\nGenerated Password:", password)
