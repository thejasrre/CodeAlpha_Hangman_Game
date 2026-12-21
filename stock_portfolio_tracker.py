import csv
import os

# Stock prices dictionary
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "MSFT": 420,
    "AMZN": 190
}

portfolio = []


# Find stock in portfolio
def find_stock(stock_name):

    for item in portfolio:
        if item["Stock"] == stock_name:
            return item

    return None


# Add stock
def add_stock():

    stock_name = input("Enter stock name: ").strip().upper()

    if stock_name not in stock_prices:
        print("Stock not found!")
        return

    try:
        quantity = int(input("Enter quantity: "))

        if quantity <= 0:
            print("Enter a valid quantity!")
            return

    except ValueError:
        print("Please enter numbers only!")
        return

    price = stock_prices[stock_name]

    existing_stock = find_stock(stock_name)

    if existing_stock:

        existing_stock["Quantity"] += quantity

        existing_stock["Total"] = (
            existing_stock["Quantity"] * price
        )

        print("Stock quantity updated successfully!")

    else:

        total = price * quantity

        portfolio.append({
            "Stock": stock_name,
            "Quantity": quantity,
            "Price": price,
            "Total": total
        })

        print("Stock added successfully!")


# View portfolio
def view_portfolio():

    if not portfolio:
        print("Your portfolio is empty!")
        return

    print("\n========== YOUR PORTFOLIO ==========")

    for item in portfolio:

        print("\nStock:", item["Stock"])
        print("Quantity:", item["Quantity"])
        print("Price: $", item["Price"])
        print("Investment: $", item["Total"])

    total = sum(item["Total"] for item in portfolio)

    print("\nTotal Investment: $", total)


# Update stock
def update_stock():

    stock_name = input(
        "Enter stock name to update: "
    ).strip().upper()

    existing_stock = find_stock(stock_name)

    if existing_stock is None:
        print("Stock not found!")
        return

    try:
        new_quantity = int(input("Enter new quantity: "))

        if new_quantity <= 0:
            print("Enter a valid quantity!")
            return

    except ValueError:
        print("Please enter numbers only!")
        return

    existing_stock["Quantity"] = new_quantity

    existing_stock["Total"] = (
        new_quantity * existing_stock["Price"]
    )

    print("Stock quantity updated successfully!")


# Remove stock
def remove_stock():

    stock_name = input(
        "Enter stock name to remove: "
    ).strip().upper()

    existing_stock = find_stock(stock_name)

    if existing_stock:

        portfolio.remove(existing_stock)

        print("Stock removed successfully!")

    else:
        print("Stock not found!")


# Search stock
def search_stock():

    stock_name = input(
        "Enter stock name to search: "
    ).strip().upper()

    existing_stock = find_stock(stock_name)

    if existing_stock:

        print("\n========== STOCK DETAILS ==========")

        print("Stock Name:", existing_stock["Stock"])
        print("Quantity:", existing_stock["Quantity"])
        print("Price: $", existing_stock["Price"])
        print("Investment: $", existing_stock["Total"])

    else:
        print("Stock not found in your portfolio!")


# Portfolio summary
def portfolio_summary():

    if not portfolio:
        print("Your portfolio is empty!")
        return

    total_quantity = sum(
        item["Quantity"] for item in portfolio
    )

    total_investment = sum(
        item["Total"] for item in portfolio
    )

    highest_stock = max(
        portfolio,
        key=lambda item: item["Total"]
    )

    average_investment = (
        total_investment / len(portfolio)
    )

    print("\n========== PORTFOLIO SUMMARY ==========")

    print("Total Different Stocks:", len(portfolio))

    print("Total Share Quantity:", total_quantity)

    print("Total Investment: $", total_investment)

    print("Highest Investment Stock:", highest_stock["Stock"])

    print("Highest Stock Investment: $", highest_stock["Total"])

    print(
        "Average Investment per Stock: $",
        round(average_investment, 2)
    )


# Save portfolio to CSV
def save_portfolio():

    file_path = os.path.join(
        os.path.dirname(os.path.abspath(__file__)),
        "portfolio.csv"
    )

    with open(file_path, "w", newline="") as file:

        writer = csv.writer(file)

        writer.writerow([
            "Stock Name",
            "Quantity",
            "Price",
            "Total Investment"
        ])

        grand_total = 0

        for item in portfolio:

            writer.writerow([
                item["Stock"],
                item["Quantity"],
                item["Price"],
                item["Total"]
            ])

            grand_total += item["Total"]

        writer.writerow([
            "GRAND TOTAL", "", "", grand_total
        ])

    print("Portfolio saved successfully!")
    print("File: portfolio.csv")

# Load portfolio from CSV
def load_portfolio():

    file_path = os.path.join(
        os.path.dirname(os.path.abspath(__file__)),
        "portfolio.csv"
    )

    if not os.path.exists(file_path):
        print("No saved portfolio found.")
        return

    try:

        with open(file_path, "r", newline="") as file:

            reader = csv.DictReader(file)

            for row in reader:

                stock_name = row["Stock Name"].strip().upper()

                if stock_name not in stock_prices:
                    continue

                quantity = int(row["Quantity"])
                price = int(row["Price"])

                if quantity <= 0:
                    continue

                portfolio.append({
                    "Stock": stock_name,
                    "Quantity": quantity,
                    "Price": price,
                    "Total": quantity * price
                })

        print("Previous portfolio loaded successfully!")

    except (OSError, ValueError, KeyError, csv.Error) as error:

        print("Unable to load portfolio:", error)
        
# Load previously saved portfolio
load_portfolio()


# Main menu
while True:

    print("\n====================================")
    print("       STOCK PORTFOLIO TRACKER")
    print("====================================")

    print("1. Add Stock")
    print("2. View Portfolio")
    print("3. Update Stock")
    print("4. Remove Stock")
    print("5. Search Stock")
    print("6. Portfolio Summary")
    print("7. Save Portfolio")
    print("8. Exit")

    choice = input("\nEnter your choice: ").strip()
    
    if choice == "1":
        add_stock()

    elif choice == "2":
        view_portfolio()

    elif choice == "3":
        update_stock()

    elif choice == "4":
        remove_stock()

    elif choice == "5":
        search_stock()

    elif choice == "6":
        portfolio_summary()

    elif choice == "7":
        save_portfolio()

    elif choice == "8":

        save_portfolio()

        print("\nThank you for using Stock Portfolio Tracker!")
        break

    else:
        print("Invalid choice! Please select 1 to 8.")