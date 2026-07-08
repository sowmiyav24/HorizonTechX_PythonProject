# Stock Portfolio Tracker

# Hardcoded stock prices
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "MSFT": 330,
    "AMZN": 130
}

portfolio = {}
total_investment = 0

print("Available Stocks:")
for stock, price in stock_prices.items():
    print(stock, ":", price)

# User input
num_stocks = int(input("\nHow many different stocks do you want to add? "))

for i in range(num_stocks):
    stock_name = input("\nEnter stock symbol: ").upper()

    if stock_name in stock_prices:
        quantity = int(input("Enter quantity: "))
        portfolio[stock_name] = quantity

        # Calculate investment value
        total_investment += stock_prices[stock_name] * quantity

    else:
        print("Stock not found in price list!")

# Display portfolio
print("\n--- Portfolio Summary ---")

for stock, quantity in portfolio.items():
    value = stock_prices[stock] * quantity
    print(stock, "Quantity:", quantity, "Value: $", value)

print("\nTotal Investment Value: $", total_investment)


# Optional: Save result to CSV file
save = input("\nDo you want to save the report? (yes/no): ").lower()

if save == "yes":
    with open("portfolio_report.csv", "w") as file:
        file.write("Stock,Quantity,Price,Value\n")

        for stock, quantity in portfolio.items():
            value = stock_prices[stock] * quantity
            file.write(f"{stock},{quantity},{stock_prices[stock]},{value}\n")

        file.write(f"\nTotal Investment,{total_investment}")

    print("Report saved as portfolio_report.csv")
else:
    print("Report not saved.")