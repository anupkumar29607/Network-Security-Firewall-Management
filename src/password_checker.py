import re

def check_password_strength(password):
    score = 0
    feedback = []

    if len(password) >= 8:
        score += 1
    else:
        feedback.append("Use at least 8 characters.")

    if len(password) >= 12:
        score += 1

    if re.search(r"[A-Z]", password):
        score += 1
    else:
        feedback.append("Add an uppercase letter.")

    if re.search(r"[a-z]", password):
        score += 1
    else:
        feedback.append("Add a lowercase letter.")

    if re.search(r"\d", password):
        score += 1
    else:
        feedback.append("Add a number.")

    if re.search(r"[^A-Za-z0-9]", password):
        score += 1
    else:
        feedback.append("Add a special character.")

    common = ["password", "123456", "12345678", "qwerty", "admin"]
    if password.lower() in common:
        score = 0
        feedback.append("Avoid common passwords.")

    if score <= 2:
        strength = "WEAK"
    elif score <= 4:
        strength = "MEDIUM"
    else:
        strength = "STRONG"

    return strength, score, feedback


def run():
    password = input("Enter a password to test: ")
    strength, score, feedback = check_password_strength(password)

    print("\nPassword Strength:", strength)
    print("Score:", score, "/ 6")

    if feedback:
        print("\nRecommendations:")
        for item in feedback:
            print("-", item)
    else:
        print("Good password characteristics detected.")
