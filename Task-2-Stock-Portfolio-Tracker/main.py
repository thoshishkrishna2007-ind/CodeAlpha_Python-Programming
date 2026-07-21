"""
==============================================================
           CODEALPHA PYTHON PROGRAMMING INTERNSHIP
                TASK 2 - STOCK PORTFOLIO TRACKER
==============================================================

Developed By : VENKAT THOSHISH KRISHNA

Description:
-------------
This is a simple Stock Portfolio Tracker that calculates
the total investment value based on manually defined
stock prices.

Features:
---------
✔ User enters stock symbols and quantity
✔ Uses predefined stock prices
✔ Calculates investment value
✔ Displays complete portfolio summary
✔ Saves report to a text file
✔ Beginner-friendly code

Concepts Used:
--------------
• Dictionary
• Loops
• Functions
• Input/Output
• File Handling
• Basic Arithmetic

==============================================================
"""

# ------------------------------------------------------------
# Predefined Stock Prices
# ------------------------------------------------------------

stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 170,
    "MSFT": 420,
    "AMZN": 190
}


# ------------------------------------------------------------
# Main Function
# ------------------------------------------------------------

def stock_tracker():

    print("=" * 60)
    print("        📈 STOCK PORTFOLIO TRACKER 📈")
    print("=" * 60)

    print("\nAvailable Stocks\n")

    for stock, price in stock_prices.items():
        print(f"{stock:<8} : ${price}")

    print("\nType 'done' when finished.\n")

    portfolio = {}

    while True:

        stock = input("Enter Stock Symbol : ").upper()

        if stock == "DONE":
            break

        if stock not in stock_prices:
            print("❌ Stock not available.\n")
            continue

        try:
            quantity = int(input("Enter Quantity     : "))

            if quantity <= 0:
                print("Quantity should be greater than zero.\n")
                continue

            if stock in portfolio:
                portfolio[stock] += quantity
            else:
                portfolio[stock] = quantity

        except ValueError:
            print("Please enter a valid number.\n")

    total = 0

    print("\n" + "=" * 60)
    print("              PORTFOLIO SUMMARY")
    print("=" * 60)

    report = []
    report.append("STOCK PORTFOLIO REPORT\n")
    report.append("=" * 45 + "\n")

    for stock, quantity in portfolio.items():

        price = stock_prices[stock]
        value = quantity * price
        total += value

        print(f"{stock:<8} Qty:{quantity:<5} Price:${price:<5} Value:${value}")

        report.append(
            f"{stock}   Quantity:{quantity}   Price:${price}   Value:${value}\n"
        )

    print("-" * 60)
    print(f"Total Investment Value : ${total}")

    report.append("\n")
    report.append(f"Total Investment Value : ${total}")

    with open("portfolio_report.txt", "w") as file:
        file.writelines(report)

    print("\n📄 Portfolio report saved as 'portfolio_report.txt'")
    print("\nThank you for using the Stock Portfolio Tracker!")


# ------------------------------------------------------------
# Program Entry
# ------------------------------------------------------------

if __name__ == "__main__":
    stock_tracker()