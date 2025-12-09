import os
import platform
import matplotlib.pyplot as plt


def clear_screen():
    system_name = platform.system()
    if system_name == "Windows":
        os.system("cls")
    else:
        os.system("clear")


def sortStocks(stock_list):
    """
    Sort the list of Stock objects in-place by their symbol.
    """
    stock_list.sort(key=lambda s: s.symbol)


def sortDailyData(stock_or_list):
    """
    Sort daily data by date.

    - If a single Stock object is passed, sort that stock's DataList.
    - If a list of Stock objects is passed, sort each one's DataList.
    """
    from stock_class import Stock  
    if isinstance(stock_or_list, list):
        for s in stock_or_list:
            if isinstance(s, Stock):
                s.DataList.sort(key=lambda d: d.date)
    else:
        stock_or_list.DataList.sort(key=lambda d: d.date)

def display_stock_chart(stock_list, symbol):
    """
    Display a simple line chart of closing price over time
    for the given ticker symbol using matplotlib.
    """
    target_stock = None
    for stock in stock_list:
        if stock.symbol.upper() == symbol.upper():
            target_stock = stock
            break

    if target_stock is None:
        print(f"*** Stock {symbol} not found ***")
        return

    if len(target_stock.DataList) == 0:
        print(f"*** No price history for {symbol} ***")
        return

    sortDailyData(target_stock)

    dates = [d.date for d in target_stock.DataList]
    closes = [d.close for d in target_stock.DataList]

    plt.figure(figsize=(10, 5))
    plt.plot(dates, closes, marker="o", linestyle="-")
    plt.title(f"{target_stock.symbol} Closing Price History")
    plt.xlabel("Date")
    plt.ylabel("Closing Price ($)")
    plt.grid(True)

    plt.tight_layout()
    plt.show()
