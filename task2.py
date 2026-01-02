stock_prices = {
    "TATA": 3100,
    "INFY": 1500,
    "RELIANCE": 2800
}

total_investment = 0

print("Stock Portfolio Tracker")

for stock in stock_prices:
    quantity = int(input(f"Enter quantity of {stock}: "))
    investment = quantity * stock_prices[stock]
    total_investment += investment

print("Total Investment Value: ₹", total_investment)
