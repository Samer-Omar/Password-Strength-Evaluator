import re
import random
import string    

def ask_about_where_you_need_use_password():
    print("Imagine Google or a similar service introduces a new type of password tier:")
     ##
    while True:
        print("1. Basic Password")
        print("2. Advanced Password")
        print("3. Super Secure (Google-style) Password")

        choice = input(
            "Which level of password would you prefer to use? (Enter 1, 2, or 3): ")

        if choice == '1':
            print(
                "You selected Basic Password. This is a simple password with minimum requirements.")
            break
        elif choice == '2':
            print("You selected Advanced Password. This type would require a mix of letters, numbers, and special characters.")
            break
        elif choice == '3':                          ##            
            print("You selected Super Secure Password. This would include extra layers such as multi-factor authentication, advanced encryption, and more.")
            break
        else:
            print("Invalid choice. Please select a valid option.")

    return choice


# Ask about Google-style password tiers
ask_about_where_you_need_use_password()


def check_password_strength(password):
    # Password strength criteria

    if len(password) < 8:
        return "Bad", suggest_stronger_password()  # Password is too short

    elif not re.search(r'[A-Za-z]', password):
        return "Bad", suggest_stronger_password()  # Password must contain letters

    elif not re.search(r'[0-9]', password):
        return "Weak", suggest_stronger_password()  # Password should contain numbers

    elif not re.search(r'[A-Z]', password):
        # Password should contain at least one uppercase letter
        return "Weak", suggest_stronger_password()

    elif not re.search(r'[a-z]', password):
        # Password should contain at least one lowercase letter
        return "Weak", suggest_stronger_password()

    elif not re.search(r'[!@#$%^&*(),.?":{}|<>]', password):
        # Password should contain at least one special character
        return "Weak", suggest_stronger_password()

    else:
        return "Strong", "No modification needed"  # Password meets the criteria


def suggest_stronger_password():
    # Suggest a strong password with random combination of characters (length > 24)
    password = ''.join(random.choices(string.ascii_uppercase + string.ascii_lowercase +
                       string.digits + string.punctuation,k=30))  # Length of 30 characters
    return password


# User input for password
password = input("Enter your password: ")
strength, suggestion = check_password_strength(password)
print(f"Your password is {strength}.")
print(f"Suggested strong password: {suggestion}")
