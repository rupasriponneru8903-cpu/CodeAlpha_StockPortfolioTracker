stocks = {
    "tcs": 3500,
    "infosys": 1500,
    "reliance": 2800
}

stock_name = input("Enter stock name: ").lower()
quantity = int(input("Enter quantity: "))

price = stocks[stock_name]

total = price * quantity

print("Total Value = ₹", total)
