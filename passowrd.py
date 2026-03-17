import re
def is_valid_password(password):
    pattern = re.compile(r'^(?=.*[A-Z])(?=.*[a-z])(?=.*\d)(?=.*[@$!%*?&])[A-Za-z\d@$!%*?&]+$')
    return bool(pattern.match(password))

def main():
    while True:
        password = input("Enter your password: ")
        if is_valid_password(password):
            print("Valid password!")
            break
        else:
            print("Password must contain at least one uppercase letter, one lowercase letter, one special character, and one number.")

if __name__ == "__main__":
    main()