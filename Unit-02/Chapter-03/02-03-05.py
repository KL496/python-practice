product_reveune = int(input())
product_costs = int(input())

profit = product_reveune - product_costs

if profit > 0:
    print(profit)
else:
    print("not profitable")