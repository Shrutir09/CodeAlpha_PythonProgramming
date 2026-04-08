# Stock Portfolio Tracker

def stock_tracker():
    # Predefined stock prices
    stock_prices = {
        "AAPL": 180,
        "TSLA": 250,
        "GOOG": 2700,
        "MSFT": 320
    }

    portfolio = {}
    total_investment = 0

    print("Enter your stocks (type 'done' to finish):")

    while True:
        stock = input("Stock name: ").upper()

        if stock == "DONE":
            break

        if stock not in stock_prices:
            print("Stock not available in database!")
            continue

        quantity = int(input("Quantity: "))
        portfolio[stock] = quantity

    print("\n----- Portfolio Summary -----")

    for stock, qty in portfolio.items():
        price = stock_prices[stock]
        investment = price * qty
        total_investment += investment

        print(f"{stock}: {qty} shares × {price} = {investment}")

    print(f"\nTotal Investment = {total_investment}")

    # Save to file
    with open("portfolio.txt", "w") as file:
        file.write("Portfolio Summary\n")
        for stock, qty in portfolio.items():
            file.write(f"{stock}: {qty} shares\n")
        file.write(f"Total Investment: {total_investment}")

    print("Data saved to portfolio.txt")

# Run
stock_tracker()