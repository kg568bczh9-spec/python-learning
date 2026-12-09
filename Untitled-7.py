print("==== GOLD SHOP INVOICE ====")
invoice_number = input("enter invoice number:")
print("invoice number:", invoice_number)
invoice_date = input("enter invoice date:")
print("date:", invoice_date)
customer_name = input("enter customer name:")
print("customer name:",customer_name)
gold_price = float(input("enter gold price:"))
weight = float(input("enter weight:"))
count = int(input("enter count"))
wage = float(input("enter wage percent:"))
profit = float(input("enter profit percent:"))
gold_total = gold_price * weight * count
total_weight = weight * count
wage_amount = gold_total * wage / 100
profit_amount = gold_total * profit / 100
tax = float(input("enter tax percent:"))
tax_amount = gold_total * tax / 100
final_price = gold_total + wage_amount + profit_amount + tax_amount
price_per_item = final_price / count``
print("gold price:", f"{gold_total:,.0f}","toman")
print("wage:", f"{wage_amount:,.0f}")
print("profit:", f"{profit_amount:,.0f}")
print("tax:", f"{tax_amount:,.0f}")
print("final price:", f"{final_price:,.0f}")
print("==============================")
print("======= FINAL INVOICE =======")
print("invoice number:", invoice_number)
print("date:", invoice_date)
print("customer name:", customer_name)
print("weight per item:", weight, "gram")
print("number of items:", count)
print("total weight:", total_weight, "gram")
print("price per item:", f"{price_per_item:,.0f}","toman")
print("==============================")