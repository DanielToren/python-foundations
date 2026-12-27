import random
secret = random.randint(1, 100)
attempts = 0
while True:
    attempts = attempts + 1
    guess = int(input("Your guess: "))
    if guess == secret:
        print("correct!")
        break
    elif guess < secret:
        print("too low!")
    else:
        print("too high!")
print(f"You needed {attempts} attempts")            

