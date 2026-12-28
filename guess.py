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
        if attempts >= 7:
            print(f"You reached the attempt limit, the secret number is {secret}")
            break
        print("too low!")
    else:
        if attempts >= 7:
            print(f"You reached the attempt limit, the secret number is {secret}")
            break
        print("too high!")
print(f"You needed {attempts} attempts")            

