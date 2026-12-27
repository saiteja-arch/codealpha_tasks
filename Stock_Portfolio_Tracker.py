
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 170,
    "MSFT": 420
}

portfolio = {}

print("Welcome to Stock Portfolio Tracker!")

while True:
    stock = input("\nEnter stock name (or DONE to finish): ").upper().strip()

    if stock == "DONE":
        break

    if stock not in stock_prices:
        print("Stock not available!")
        continue

    try:
        quantity = int(input("Enter quantity: "))

        if quantity <= 0:
            print("Quantity must be positive!")
            continue

        portfolio[stock] = portfolio.get(stock, 0) + quantity

    except ValueError:
        print("Please enter a valid number!")

total_investment = 0

print("\n----- PORTFOLIO SUMMARY -----")

for stock, quantity in portfolio.items():
    price = stock_prices[stock]
    investment = price * quantity

    total_investment += investment

    print(stock, "Quantity:", quantity,
          "Price:", price, "Investment:", investment)

print("\nTotal Investment:", total_investment)

with open("portfolio.txt", "w") as file:
    file.write("Stock Portfolio Summary\n")

    for stock, quantity in portfolio.items():
        investment = stock_prices[stock] * quantity
        file.write(f"{stock}: Quantity={quantity}, Investment={investment}\n")

    file.write(f"Total Investment: {total_investment}\n")

print("Portfolio saved successfully!")
