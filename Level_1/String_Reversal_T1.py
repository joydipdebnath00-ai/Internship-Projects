def String_reversal():
    return reverse_string

while True:
    str = input(" ↪ Enter your string -> ")
    reverse_string =  str[::-1]
    print("Reversed Successfully ✓")
    print(f"Here is the result -> {reverse_string}")

    choice = input("Are you want to give another string ? (yes / No):  ").lower().strip()
    if(choice == "yes"):
        continue
    else:
        print("Thanks for use our system...")
        break
