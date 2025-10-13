import random

# start (generate number, intro)
print("Welcome to the Guess The Number Game")
secret_number = random.randint(1, 20)

# assign guess
guess = None

# guess loop
while guess != secret_number:
    guess = int(input("Guess a number between 1-20: "))
    if guess < secret_number:
        print("Too low!")
    elif guess > secret_number:
        print("Too high!")
    else:
        print("Correct!!")
