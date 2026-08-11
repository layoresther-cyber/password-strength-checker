password = input("Enter your password: ")

# A short list of very common/leaked passwords
common_passwords = [
    "password", "123456", "123456789", "qwerty", "abc123",
    "password1", "111111", "letmein", "admin", "welcome"
]

has_number = any(char.isdigit() for char in password)
has_uppercase = any(char.isupper() for char in password)
has_lowercase = any(char.islower() for char in password)
has_symbol = any(not char.isalnum() for char in password)
is_common = password.lower() in common_passwords

print("Has number:", has_number)
print("Has uppercase:", has_uppercase)
print("Has lowercase:", has_lowercase)
print("Has symbol:", has_symbol)
print("Length:", len(password))
print("Is a common/leaked password:", is_common)

if len(password) < 8 or is_common:
    strength = "Weak"
elif has_number and has_uppercase and has_lowercase and has_symbol and len(password) >= 8:
    strength = "Strong"
else:
    strength = "Medium"

print("Password strength:", strength)