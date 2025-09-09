# Ask user for a password
password = input("Enter a password: ")

# Check if password is strong (8+ characters, has uppercase, number)
if len(password) >= 8 and any(c.isupper() for c in password) and any(c.isdigit() for c in password):
    print("Strong password! Good job!")
else:
    print("Weak password! Make it longer with uppercase letters and numbers.")