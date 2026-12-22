print("================================")
print("    PASSWORD STRENGTH ANALYZER")
print("================================")

password = input("Enter your password: ")

score = 0
suggestions = []

# Check password length
if len(password) >= 8:
    score += 1
else:
    suggestions.append("Use at least 8 characters")

# Check uppercase
if any(char.isupper() for char in password):
    score += 1
else:
    suggestions.append("Add an uppercase letter")

# Check lowercase
if any(char.islower() for char in password):
    score += 1
else:
    suggestions.append("Add a lowercase letter")

# Check numbers
if any(char.isdigit() for char in password):
    score += 1
else:
    suggestions.append("Add a number")

# Check special characters
if any(not char.isalnum() for char in password):
    score += 1
else:
    suggestions.append("Add a special character")

# Check common weak passwords
common_passwords = ["password", "12345678", "qwerty123"]

if password.lower() in common_passwords:
    score = 0
    suggestions.append("Avoid commonly used passwords")

# Display result
print("\nPassword Analysis Result")

if score <= 2:
    print("Password Strength: Weak")
elif score <= 4:
    print("Password Strength: Medium")
else:
    print("Password Strength: Strong")

if suggestions:
    print("\nSuggestions to improve your password:")
    for suggestion in suggestions:
        print("-", suggestion)
else:
    print("Great! Your password meets all basic checks.")

print("\nPassword checking completed!")