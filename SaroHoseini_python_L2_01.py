#Regex and getpass Madule import
import re
import getpass

def password_check(username, password, age):
    passes = []
    fails = []
    score = 0

    #empty pass check
    if password:
        passes.append("Password is not empty.")
    else:
        print("Password should not be empty!")        
        return 
    #condition 1
    if len(password) > 8:
        score += 1
        passes.append("Password length is ok.")
    else:
        fails.append("Password is shorter than 9 characters.")

    #condition 2
    if re.search(r"[A-Za-z]", password):
        score += 1
        passes.append("contains at least one english letter.")
    else:
        fails.append("Password does not contain any english letters.")

    #condition 3
    if re.search(r"[$@!]", password):
        score += 1
        passes.append("contains at least one special character ($ @ !).")
    else:
        fails.append("Password does not contain any of $ @ !.")

    #condition 4
    if re.search(r"[A-Z]", password):
        score += 1
        passes.append("Contains at least one uppercase English letter.")
    else:
        fails.append("Password does not contain any uppercase English letters.")

    #condition 5
    if password != username:
        score += 1
        passes.append("Password is not identical to the username.")
    else:
        fails.append("Password cannot be the same as the username.")

    #condition 6
    if password != username.swapcase():
        score += 1
        passes.append("Password is not the swapcase version of the username.")
    else:
        fails.append("Password cannot be the swapcase version of the username.")

    #condition 7 
    # (Here, if the length of the password and username are equal, 
    # we can check for possible character substitutions.
    # So we compare the characters one by one.
    # In the next steps, if the corresponding characters are equal, 
    # the loop continues.
    # If a substitution has occurred, the loop also continues.
    # Since in condition 5 we already checked that the username 
    # and password are not exactly the same,
    # if they were identical, they would have already been rejected.
    # Therefore, if the loop reaches the end, it means that either
    # the password is a full substitution of the username 
    # or at least one substitution has occurred,
    # and thus the appropriate message will be printed.
    # The 'valid' variable is also added for correct scoring,
    # because if the loop stops, no score will be given.
    if len(password) == len(username):
        sub_happen = False
        valid = True
        for i in range(len(username)):
            u = username[i].lower()
            p = password[i].lower()

            if p == u:
                continue

            if (u == "a" and p == "@" or 
            u == "i" and p == "!" or 
            u == "s" and p == "$" or 
            u == "o" and p == "0"):
                sub_happen = True
                continue

            valid = False
            break
        if valid and sub_happen:
            fails.append("Password cannot be a special-character version of the username.")
        else:
            score += 1
            passes.append("Password is not a special-character version of the username.")
    else:
        score += 1
        passes.append("Password is not a special-character version of the username.")

    #condition 8 
    if password.lower() not in [p.lower() for p in common_passwords]:
        score += 1
        passes.append("Password is not a common password.")
    else:
        fails.append("Password is a common password.")

    #condition for possible age use in passowrd
    if age in password:
        fails.append("You used your age in your password.")

    #security level review
    if score == 8:
        level = "strong"

    elif 4 <= score <= 7:
        level = "medium"

    else:
        level = "very weak"

    #review check results 
    print("\nfilter checks:")
    for msg in passes:
        print(msg)
    for msg in fails:
        print(msg)

    print(f"final score: {score} / 8")
    print(f"security level: {level}")


#common pass list that we will need for pass strength check
common_passwords = [
    "123456", "12345678", "12345", "111111", "123456789",
    "qwerty", "asdfgh", "zxcvbnm", "password", "admin", "P@s$w0rd"]


#getting user inputs
username = input("Please Enter Your Username : ").strip()
password = getpass.getpass("Please Enter Your Password : ").strip()
age = input("Please enter your year of birth : ").strip()

password_check(username, password, age)