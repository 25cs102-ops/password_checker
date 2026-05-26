import re

# Common weak passwords list (you can expand this)
COMMON_PASSWORDS = [
    "password", "123456", "12345678", "qwerty", "abc123",
    "password123", "admin", "letmein"
]

def check_length(password):
    return len(password) >= 8

def check_upper(password):
    return bool(re.search(r"[A-Z]", password))

def check_lower(password):
    return bool(re.search(r"[a-z]", password))

def check_digit(password):
    return bool(re.search(r"\d", password))

def check_special(password):
    return bool(re.search(r"[!@#$%^&*(),.?\":{}|<>]", password))

def check_common(password):
    return password.lower() not in COMMON_PASSWORDS

def calculate_entropy(password):
    pool = 0
    if check_lower(password): pool += 26
    if check_upper(password): pool += 26
    if check_digit(password): pool += 10
    if check_special(password): pool += 32

    if pool == 0:
        return 0

    entropy = len(password) * (pool.bit_length())
    return entropy

def analyze_password(password):
    score = 0
    feedback = []

    if check_length(password):
        score += 1
    else:
        feedback.append("Use at least 8 characters")

    if check_upper(password):
        score += 1
    else:
        feedback.append("Add uppercase letters")

    if check_lower(password):
        score += 1
    else:
        feedback.append("Add lowercase letters")

    if check_digit(password):
        score += 1
    else:
        feedback.append("Include numbers")

    if check_special(password):
        score += 1
    else:
        feedback.append("Use special characters (!@#$...)")

    if check_common(password):
        score += 1
    else:
        feedback.append("Avoid common passwords")

    entropy = calculate_entropy(password)

    # Strength classification
    if score <= 2:
        strength = "Weak"
    elif score <= 4:
        strength = "Medium"
    else:
        strength = "Strong"

    return {
        "strength": strength,
        "score": score,
        "entropy": entropy,
        "feedback": feedback
    }

# -------- MAIN PROGRAM --------
if __name__ == "__main__":
    password = input("Enter your password: ")

    result = analyze_password(password)

    print("\n--- Password Analysis ---")
    print(f"Strength : {result['strength']}")
    print(f"Score    : {result['score']}/6")
    print(f"Entropy  : {result['entropy']}")

    if result["feedback"]:
        print("\nSuggestions to improve:")
        for tip in result["feedback"]:
            print(f"- {tip}")
    else:
        print("\nExcellent password! 🔐")