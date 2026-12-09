import time
import os
n=0
m=0
h=0
while h < 24:
    while m < 60:
        while n < 60:
            print(h,":",m,":",n)
            n+=1
            time.sleep(0.001)
            os.system("cls")
        m=m+1
        n=0
    h=h+1
    m=0