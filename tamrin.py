num1=int(input("please enter a number:"))
num2=int(input("please enter a number:"))
num3=int(input("please enter a number:"))
if num1>num2>num3:
    print(num1)
    if num2>num1>num3:
        print(num2)
        if num3>num2>num1:
            print(num3)

