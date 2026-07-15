
print("⁂⁂⁂⁂⁂⁂⁂⁂⁂⁂⁂⁂⁂⁂⁂")
print("Welcome to our calulator")
print("⁂⁂⁂⁂⁂⁂⁂⁂⁂⁂⁂⁂⁂⁂⁂")

V1 = int(input("↪ Enter first number  ⋙ "))
V2 = int(input("↪ Enter second number ⋙ "))

while True:
    choice = input("↪ Enter an operator to perform operation (+, -, *, /, %) -> ")

    if choice == "+":
        print(f"The result for {V1} {choice} {V2} is = {V1+V2}")
    elif choice == "-":
        print(f"The result for {V1} {choice} {V2} is = {V1-V2}")
    elif choice == "*":
        print(f"The result for {V1} {choice} {V2} is = {V1*V2}")
    elif choice == "/":
        print(f"The result for {V1} {choice} {V2} is = {V1/V2}")
    elif choice == "%":
        print(f"The result for {V1} {choice} {V2} is = {V1%V2}")
    else:
        print("Invalid Choice !...") 
        break   