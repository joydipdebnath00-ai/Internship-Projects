def palindrome():
    value = str(input("Enter any word to chechk either it's a palindrome or not : "))
    result = value[::-1]

    if value == result:
        print(f"{value} is a palindrome")
        print(result)
    else:
        print(f"{value} isn't a palindrome")    

palindrome()        