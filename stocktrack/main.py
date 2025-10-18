# Hardcoded stock prices
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "MSFT": 320,
    "AMZN": 130
}

def stock_tracker():
    print("Welcome to the Stock Tracker!")
    print("Available stocks:", ", ".join(stock_prices.keys()))

    total_investment = 0
    portfolio = {}

    while True:
        stock = input("\nEnter stock symbol (or type 'done' to finish): ").upper()

        if stock == "DONE":
            break

        if stock not in stock_prices:
            print("❌ Stock not found. Please choose from available list.")
            continue

        try:
            qty = int(input(f"Enter quantity of {stock}: "))
            investment = qty * stock_prices[stock]
            portfolio[stock] = portfolio.get(stock, 0) + qty
            total_investment += investment
        except ValueError:
            print("⚠️ Please enter a valid number for quantity.")
            continue

    print("\n📊 Your Investment Summary:")
    for stock, qty in portfolio.items():
        print(f"{stock}: {qty} shares × ${stock_prices[stock]} = ${qty * stock_prices[stock]}")

    print(f"\n💰 Total Investment Value: ${total_investment}")

    # Optional: Save to file
    save = input("\nDo you want to save this summary to a file? (yes/no): ").lower()
    if save == "yes":
        with open("investment_summary.txt", "w") as file:
            file.write("Your Investment Summary:\n")
            for stock, qty in portfolio.items():
                file.write(f"{stock}: {qty} shares × ${stock_prices[stock]} = ${qty * stock_prices[stock]}\n")
            file.write(f"\nTotal Investment Value: ${total_investment}\n")
        print("✅ Summary saved to 'investment_summary.txt'.")

# Run the tracker
stock_tracker()
