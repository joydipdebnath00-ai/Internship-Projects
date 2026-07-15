import random  
secret_number = random.randint(1,100)

guess = None
print("==========================================")
print("Welcome to our number guessing game!!")
print("Guess a number between 1 and 100")
print("==========================================")


while guess != secret_number:
    print("***********************************")
    guess = int(input("Enter your guess: "))
    print("************************************")


    if guess > secret_number:
        print("--> Too high!😮. Try again")
    elif guess < secret_number:
        print("--> Too low!!.😬 Try again")
    else: 
        print("Congartulations 🥳😇! you guessed the correct number.")