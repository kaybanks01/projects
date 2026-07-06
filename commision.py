def calculate_earnings(total_sales) :
   return 200 + (total_sale * 0.09)

total_sale = 0

num_items =int(input("how many items were sold : "))

for item in range(1, num_items + 1):
    price = float(input(f"Enter price of item {item}: "))
    total_sale += price

earnings = calculate_earnings(total_sale)

print("\nTotal Sales:", total_sale)
print("Weekly Earnings:", earnings)