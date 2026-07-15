print("*******Welcome to our Email Validator************")

Ans = print("Do you have a email address? (y/n): ")

if Ans == "y":
    def Mail(Email) -> bool:
        if "@" in Email and "." in Email.split("@")[1]:
            return True
        return False

    Email = input("Enter your email ->  ")
else:
    exit

if Mail(Email):
    print(f"{Email} this is a valid email address")
else:
    print(f"{Email} This is an invalid email address")  
