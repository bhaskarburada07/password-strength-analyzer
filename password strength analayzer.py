import re
import random
import string

# List of common weak passwords
common_passwords = [
    "password",
    "123456",
    "admin",
    "qwerty",
    "abc123",
    "welcome"
]

# Function to check password strength
def analyze_password(password):
    score = 0
    feedback = []

    # Check password length
    if len(password) >= 12:
        score += 25
    elif len(password) >= 8:
        score += 15
    else:
        feedback.append("Password should be at least 8 characters long.")

    # Check uppercase letters
    if re.search(r"[A-Z]", password):
        score += 15
    else:
        feedback.append("Add at least one uppercase letter.")

    # Check lowercase letters
    if re.search(r"[a-z]", password):
        score += 15
    else:
        feedback.append("Add at least one lowercase letter.")

    # Check numbers
    if re.search(r"\d", password):
        score += 15
    else:
        feedback.append("Add at least one number.")

    # Check special characters
    if re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        score += 20
    else:
        feedback.append("Add at least one special character.")

    # Check common passwords
    if password.lower() in common_passwords:
        score = 0
        feedback.append("This is a very common password.")

    # Determine strength level
    if score >= 80:
        strength = "Strong"
    elif score >= 50:
        strength = "Moderate"
    else:
        strength = "Weak"

    return score, strength, feedback


# Function to generate strong password
def generate_password(length=14):
    characters = (
        string.ascii_letters +
        string.digits +
        "!@#$%^&*()"
    )

    password = ''.join(random.choice(characters) for _ in range(length))

    return password


# Main program
print("===================================")
print("   PASSWORD STRENGTH ANALYZER")
print("===================================")

password = input("\nEnter your password: ")

score, strength, feedback = analyze_password(password)

print("\n========== RESULT ==========")
print("Password Strength :", strength)
print("Security Score    :", str(score) + "/100")

# Show suggestions
if feedback:
    print("\nSuggestions to Improve:")
    for item in feedback:
        print("-", item)

# Suggest strong password if needed
if strength != "Strong":
    print("\nSuggested Strong Password:")
    print(generate_password())

print("\nProgram Finished.")