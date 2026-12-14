
print("========== Password Analyzer ==========")

password = input("Enter your password: ")

# 1. Count password length
print("\nPassword Length:", len(password))

# 2. Check uppercase letters
uppercase = False
lowercase = False
number = False
special = False

for char in password:

    if char.isupper():
        uppercase = True

    elif char.islower():
        lowercase = True

    elif char.isdigit():
        number = True

    else:
        special = True

# 3. Display password conditions
print("\nPassword Analysis:")

print("Contains Uppercase:", uppercase)
print("Contains Lowercase:", lowercase)
print("Contains Numbers:", number)
print("Contains Special Characters:", special)

# 4. Check password strength
if len(password) >= 8 and uppercase and lowercase and number and special:
    print("\nPassword Strength: Strong")

elif len(password) >= 6:
    print("\nPassword Strength: Medium")

else:
    print("\nPassword Strength: Weak")

print("\n========== Analysis Complete ==========")
