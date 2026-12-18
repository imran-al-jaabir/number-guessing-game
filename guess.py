import random

secret_number = random.randint(1,9)
guess_count = 0
while guess_count <5:
    guess = int(input("Guess the number: "))
    guess_count +=1
    if secret_number == guess:
        print("You won the game!")
        break
    else:
        if guess < secret_number:
            print("Too low! Try bigger number.")
        else:
            print("Too high! Try lower number.")
else:
    print("You failed!")













