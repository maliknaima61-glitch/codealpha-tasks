# Stock prices (fixed, written by us)
stock_prices = {"AAPL": 180, "TSLA": 250, "GOOGL": 140, "MSFT": 330}

portfolio = {}   # stores what the user buys

print("Stock Portfolio Tracker")
print("Available stocks:", ", ".join(stock_prices))

# Ask the user again and again
while True:
    name = input("\nEnter stock name (or type done): ").upper().strip()

    if name == "DONE":
        break

    if name not in stock_prices:
        print("Stock not found. Try again.")
        continue

    qty = input("Enter quantity: ")

    if not qty.isdigit() or int(qty) <= 0:
        print("Please enter a whole number like 5.")
        continue

    qty = int(qty)
    portfolio[name] = portfolio.get(name, 0) + qty
    print("Added", qty, "of", name)

# Show the result
total = 0
lines = []

print("\n--- Your Portfolio ---")
for name, qty in portfolio.items():
    value = stock_prices[name] * qty
    total += value
    line = f"{name}: {qty} x ${stock_prices[name]} = ${value}"
    print(line)
    lines.append(line)

print("Total investment: $" + str(total))

# Save to a text file
with open("portfolio.txt", "w") as file:
    for line in lines:
        file.write(line + "\n")
    file.write("Total investment: $" + str(total) + "\n")

print("Result saved in portfolio.txt")
