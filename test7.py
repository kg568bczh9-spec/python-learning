import random
number = random.randint(1, 100)
guess = random.randint(1, 100)
count = 1
print(guess)
while guess < number or guess > number:
    guess = random.randint(1, 100)
    count = count + 1
    print(guess)
    if guess == number:
        break
print("the number was:", number)
print("total attempts:", count)