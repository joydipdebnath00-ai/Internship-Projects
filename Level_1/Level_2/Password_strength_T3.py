import string

def Password_checker(Password):
    score = 0

    if len(Password) >= 8:
        score += 1

    if any (char.isupper() for char in Password):
        score += 1

    if any (char.islower() for char in Password):
        score += 1

    if any (char.isdigit() for char in Password):
        score += 1

    if any (char in string.punctuation for char in Password):
        score += 1


    if score <= 2:
        return "Weak Password"
    elif score <= 4:
        return "Medium Password"
    else:
        return "Strong Password"

Password = input("Enter your password: ")            

result = Password_checker(Password)

print("Password Strength:", result)