import bcrypt
from pathlib import Path

USERS_FILE = Path(__file__).parent / "DATA" / "users.txt"


def hash_password(password):
    binary_password = password.encode('utf-8')
    salt = bcrypt.gensalt()
    hashed_password = bcrypt.hashpw(binary_password, salt)
    return hashed_password.decode('utf-8')


def username_exists(username, users_file):
    if not users_file.exists():
        return False
    username_lower = username.lower()
    with open(users_file, "r") as f:
        for line in f:
            line = line.strip()
            if line == "":
                continue
            stored_username, _ = line.split(",")
            if stored_username.lower() == username_lower:
                return True
    return False


def check_password_requirements(password):
    if len(password) < 8:
        print("Password must be at least 8 characters long")
        return False
    has_letter = any(character.isalpha() for character in password)
    has_number = any(character.isdigit() for character in password)

    if not has_letter:
        print("Password needs at least one letter")
        return False
    if not has_number:
        print("Password needs at least one number")
        return False

    print("Password requirements met")
    return True


def register_user(username, password, users_file):
    username = username.strip()
    if username_exists(username,users_file):
        print("This username is already taken! Choose another one.")
        return ( False, "Username already exists")

    valid = check_password_requirements(password)
    if not valid:
        print("Registration failed, please try again!")
        return (False, "Password does not meet requirements")

    hashed_password = hash_password(password)
    with open(users_file, "a") as f:
        f.write(f"{username},{hashed_password}\n")
    print(f"User {username} registered successfully!")
    return (True, "Registration successful")


def is_valid_password(password, hashed_password):
    return bcrypt.checkpw(password.encode('utf-8'), hashed_password.encode('utf-8'))


def login_user(username, password, users_file):
    username = username.strip()
    max_attempts = 3

    if not users_file.exists():
        return(False, "Username not found")
    with open(users_file, "r") as f:
        for line in f:
            line = line.strip()
            if line == "":
                continue
            stored_username, stored_hashed_password = line.split(",")
            if username == stored_username:
                for attempt in range(1, max_attempts + 1):
                    if is_valid_password(password, stored_hashed_password):
                        print(f"Login successful! Welcome, {username}!")
                        return (True, "Login succesful")
                    else:
                        remaining = max_attempts - attempt
                        if remaining > 0:
                            print(f"Incorrect password! You have {remaining} attempt(s) left.")
                            password = input("Enter your password again: ")
                print("Too many failed attempts! Login locked.")
                return (False, "Too many failed attempts")
    print("Username not found!")
    return (False, "Username not found")
   

if __name__ == "__main__":
    while True:
        print("\nMAIN MENU")
        choice = input("Do you want to (1) Register or (2) Login (3) Exit? ")
        if choice == "1":
            print("\nPASSWORD RULES:")
            print("- Minimum 8 characters")
            print("- At least one letter")
            print("- At least one number")
            username = input("Enter your username: ")
            password = input("Enter your password: ")
            register_user(username, password)
        elif choice == "2":
            username = input("Enter your username: ")
            password = input("Enter your password: ")
            login_user(username, password)
        elif choice == "3":
            print("Exiting the program. Goodbye!")
            break
        else:
            print("Invalid choice! Please enter 1, 2 or 3.")
 