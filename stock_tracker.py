stocks = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOG": 140
}

name = input("Enter stock name: ").upper()
quantity = int(input("Enter quantity: "))

if name in stocks:
    total = stocks[name] * quantity
    print("Total investment value:", total)
else:
    print("Stock not available")