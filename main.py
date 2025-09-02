import re

def check_password_strength(password):
    length_error = len(password) < 8
    lowercase_error = re.search(r"[a-z]", password) is None
    uppercase_error = re.search(r"[A-Z]", password) is None
    digit_error = re.search(r"\d", password) is None
    special_char_error = re.search(r"[!@#$%^&*(),.?\":{}|<>]", password) is None

    errors = []
    if length_error:
        errors.append("Password must be at least 8 characters long.")
    if lowercase_error:
        errors.append("Password must include at least one lowercase letter.")
    if uppercase_error:
        errors.append("Password must include at least one uppercase letter.")
    if digit_error:
        errors.append("Password must include at least one number.")
    if special_char_error:
        errors.append("Password must include at least one special character (!@#$%^&* etc.).")

    strength_points = 5 - sum([length_error, lowercase_error, uppercase_error, digit_error, special_char_error])

    if strength_points == 5:
        strength = "Strong"
    elif strength_points >= 3:
        strength = "Medium"
    else:
        strength = "Weak"

    return strength, errors

if __name__ == "__main__":
    pwd = input("Enter your password: ")
    strength, feedback = check_password_strength(pwd)

    print(f"\nPassword Strength: {strength}")
    if feedback:
        print("Suggestions to improve:")
        for f in feedback:
            print("-", f)
    else:
        print("Great password!")
