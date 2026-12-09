
import random
num=random.randint(1,10)
n=1
while n < 10:
    if num ==int(input("number :")):
        print(num) 
        break
    else:
        print("incorrect")
    n=n+1