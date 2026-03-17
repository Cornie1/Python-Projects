import re
 
valid_password = False
 
while not valid_password:
    password = input("Enter a password: ")
    if len(password) < 8:
        print("Password too short")
        continue
        #For 1 Uppercase and lowercase Value
    if not re.search("[A-Z]", password) or not re.search("[a-z]", password):
        print("Password must include both uppercase and lowercase letters")
        continue
        #For Numbers
    if not re.search("[0-9]", password):
        print("Password must contain at least one number")
        continue
        #For Special Characters
    if not re.search("[!@#$%^&*()_+{}|:<>?]", password):
        print("Password must contain at least one special character")
        continue
 
    valid_password = True

print("Password is valid.")
#Aaron Kilbride 