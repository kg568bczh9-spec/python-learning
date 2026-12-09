count = 0
while count < 2:
    username = input("enter username : ")
    password = input("enter password : ")
    if username == "ali" and password == "1357":
        print("welcome")
        break
    else:
        print("else")
    count = count + 1
if count == 2:
    print("forsat tamam shod")
    