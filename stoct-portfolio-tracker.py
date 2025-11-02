stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "AMZN": 130,
    "GOOG": 140,
    "MSFT": 330,
}
print("====Stock Portfolio Tracker ====")
portfolio = {}
totle_investment = 0.0
while True:
    stock_name = input("Enter stock symbol (AAPL/TSLA/AMZN/GOOG/MSFT) or 'done' to finish: ").upper()
    if stock_name == "DONE":
        break
    if stock_name in stock_prices:
        qty = int(input(f"Enter quantity of {stock_name}:"))
        portfolio[stock_name] = qty 
    else:
        print("Invalid stock symbol! Please try again. ")
print("\n You portfolio summary: ")
print("--------------------------")
for stock, qty in portfolio.items():
    price = stock_prices[stock]
    investment = price * qty
    totle_investment += investment
    print(f"{stock} - Quantity: {qty} price: {price}, value: {investment}")

print("-----------------------------")
print(f"Totle Investment Value:  {totle_investment}")
save = input("\nDo you want to save this report in a text file?  (y/n):").lower()
if save == "y":
    with open("portfolio_report.txt", "w") as file:
        file.write("====Portfolio Report====\n")
        for stock, qty in portfolio.items():
            file.write(f"{stock} - Quantity: {qty}, price: {stock_prices[stock]}, value: {stock_prices[stock] * qty}\n")
        file.write(f"Totle Investment Value: {totle_investment}\n")
    print("Report save as 'portfolio_report.txt'")
print("\nThank you for using Stock Portfolio Tracker")        