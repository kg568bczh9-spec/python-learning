user=input("please enter user:")
password=int(input("please enter password:"))
if user=="admin":
 if password==123:
    print("welcome admin!")
 else:
   print("login failed!!!") 
else:
  print("please try again !!!!")