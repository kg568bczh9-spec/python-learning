gold_price = int(input("enter gold price:"))
if gold_price > 15000000:
    print("high")
elif gold_price > 10000000:
    print("medium")
else:
    print("low")        