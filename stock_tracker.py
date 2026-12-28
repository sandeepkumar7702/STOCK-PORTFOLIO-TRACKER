def stock_tracker():

    # Hardcoded stock prices
    stock_prices = {
        "AAPL": 180,
        "TSLA": 250,
        "GOOGL": 140,
        "MSFT": 420,
        "AMZN": 190
    }

    portfolio = {}
    total_investment = 0

    print("====================================")
    print("       STOCK PORTFOLIO TRACKER")
    print("====================================")

    print("\nAvailable Stocks:")
    for stock, price in stock_prices.items():
        print(stock, ":", price)

    while True:
        stock_name = input(
            "\nEnter stock name (or 'done' to finish): "
        ).upper().strip()

        if stock_name == "DONE":
            break

        if stock_name not in stock_prices:
            print("Invalid stock name. Please try again.")
            continue

        try:
            quantity = int(input("Enter quantity: "))

            if quantity <= 0:
                print("Quantity must be greater than zero.")
                continue

        except ValueError:
            print("Please enter a valid number.")
            continue

        portfolio[stock_name] = (
            portfolio.get(stock_name, 0) + quantity
        )

    print("\n========== PORTFOLIO SUMMARY ==========")

    for stock, quantity in portfolio.items():
        investment = stock_prices[stock] * quantity
        total_investment += investment

        print(stock, "Quantity:", quantity,
              "Investment:", investment)

    print("--------------------------------------")
    print("Total Investment:", total_investment)
    print("--------------------------------------")

    # Save results in a text file
    with open("portfolio.txt", "w") as file:
        file.write("STOCK PORTFOLIO SUMMARY\n")

        for stock, quantity in portfolio.items():
            investment = stock_prices[stock] * quantity
            file.write(
                f"{stock} - Quantity: {quantity}, "
                f"Investment: {investment}\n"
            )

        file.write(
            f"\nTotal Investment: {total_investment}"
        )

    print("\nPortfolio saved successfully in portfolio.txt")


stock_tracker()