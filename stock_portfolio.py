# Stock Portfolio Tracker

# Hardcoded stock prices
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "MSFT": 330,
    "AMZN": 150
}

print("===== STOCK PORTFOLIO TRACKER =====")
print("Available Stocks:")
for stock in stock_prices:
    print(stock, "- $", stock_prices[stock])

total_investment = 0

n = int(input("\nHow many different stocks do you own? "))

for i in range(n):
    stock_name = input("\nEnter Stock Name: ").upper()

    if stock_name in stock_prices:
        quantity = int(input("Enter Quantity: "))
        investment = stock_prices[stock_name] * quantity
        total_investment += investment

        print("Investment in", stock_name, "= $", investment)
    else:
        print("Stock not found!")

print("\nTotal Investment Value = $", total_investment)

# Save result into a text file
file = open("portfolio.txt", "w")
file.write("Total Investment Value = $" + str(total_investment))
file.close()

print("Portfolio saved successfully in portfolio.txt")