from datetime import datetime
from stock_class import Stock, DailyData
from utilities import clear_screen, display_stock_chart, sortStocks, sortDailyData
from os import path
import stock_data

def main_menu(stock_list):
    option = ""
    while option != "0":
        clear_screen()
        print("Stock Analyzer ---")
        print("1 - Manage Stocks (Add, Update, Delete, List)")
        print("2 - Add Daily Stock Data (Date, Price, Volume)")
        print("3 - Show Report")
        print("4 - Show Chart")
        print("5 - Manage Data (Save, Load, Retrieve)")
        print("0 - Exit Program")
        option = input("Enter Menu Option: ")

        while option not in ["1", "2", "3", "4", "5", "0"]:
            clear_screen()
            print("*** Invalid Option - Try again ***")
            print("Stock Analyzer ---")
            print("1 - Manage Stocks (Add, Update, Delete, List)")
            print("2 - Add Daily Stock Data (Date, Price, Volume)")
            print("3 - Show Report")
            print("4 - Show Chart")
            print("5 - Manage Data (Save, Load, Retrieve)")
            print("0 - Exit Program")
            option = input("Enter Menu Option: ")

        if option == "1":
            manage_stocks(stock_list)
        elif option == "2":
            add_stock_data(stock_list)
        elif option == "3":
            display_report(stock_list)
        elif option == "4":
            display_chart(stock_list)
        elif option == "5":
            manage_data(stock_list)
        else:
            clear_screen()
            print("Goodbye")

def manage_stocks(stock_list):
    option = ""
    while option != "0":
        clear_screen()
        print("Manage Stocks ---")
        print("1 - Add Stock")
        print("2 - Update Shares (Buy/Sell)")
        print("3 - Delete Stock")
        print("4 - List Stocks")
        print("0 - Exit Manage Stocks")
        option = input("Enter Menu Option: ")

        if option == "1":
            add_stock(stock_list)
        elif option == "2":
            update_shares(stock_list)
        elif option == "3":
            delete_stock(stock_list)
        elif option == "4":
            list_stocks(stock_list)
        elif option == "0":
            print("Returning to Main Menu")
        else:
            print("*** Invalid Option ***")
            input("Press Enter to Continue")


def add_stock(stock_list):
    clear_screen()
    print("Add New Stock ---")
    symbol = input("Enter Ticker Symbol: ").upper().strip()
    name = input("Enter Company Name: ").strip()
    try:
        shares = float(input("Enter Number of Shares: "))
    except ValueError:
        print("*** Shares must be a number ***")
        input("Press Enter to Continue")
        return

    if not symbol or not name:
        print("*** Symbol and Name are required ***")
        input("Press Enter to Continue")
        return

    new_stock = Stock(symbol, name, shares)
    stock_list.append(new_stock)
    sortStocks(stock_list)
    print(f"Stock {symbol} added.")
    input("Press Enter to Continue")


def update_shares(stock_list):
    option = ""
    while option != "0":
        clear_screen()
        print("Update Shares ---")
        print("1 - Buy Shares")
        print("2 - Sell Shares")
        print("0 - Exit Update Shares")
        option = input("Enter Menu Option: ")

        if option == "1":
            buy_stock(stock_list)
        elif option == "2":
            sell_stock(stock_list)
        elif option == "0":
            print("Returning to Manage Stocks Menu")
        else:
            print("*** Invalid Option ***")
            input("Press Enter to Continue")


def buy_stock(stock_list):
    clear_screen()
    if len(stock_list) == 0:
        print("*** No stocks in list ***")
        input("Press Enter to Continue")
        return

    print("Buy Shares ---")
    symbol = input("Enter Ticker Symbol to Buy: ").upper().strip()
    try:
        qty = float(input("Enter Number of Shares to Buy: "))
    except ValueError:
        print("*** Shares must be a number ***")
        input("Press Enter to Continue")
        return

    for stock in stock_list:
        if stock.symbol == symbol:
            stock.buy(qty)
            print(f"Bought {qty} shares of {symbol}. Total shares: {stock.shares}")
            input("Press Enter to Continue")
            return

    print("*** Stock not found ***")
    input("Press Enter to Continue")


def sell_stock(stock_list):
    clear_screen()
    if len(stock_list) == 0:
        print("*** No stocks in list ***")
        input("Press Enter to Continue")
        return

    print("Sell Shares ---")
    symbol = input("Enter Ticker Symbol to Sell: ").upper().strip()
    try:
        qty = float(input("Enter Number of Shares to Sell: "))
    except ValueError:
        print("*** Shares must be a number ***")
        input("Press Enter to Continue")
        return

    for stock in stock_list:
        if stock.symbol == symbol:
            stock.sell(qty)
            print(f"Sold {qty} shares of {symbol}. Total shares: {stock.shares}")
            input("Press Enter to Continue")
            return

    print("*** Stock not found ***")
    input("Press Enter to Continue")


def delete_stock(stock_list):
    clear_screen()
    if len(stock_list) == 0:
        print("*** No stocks in list ***")
        input("Press Enter to Continue")
        return

    print("Delete Stock ---")
    symbol = input("Enter Ticker Symbol to Delete: ").upper().strip()

    for i, stock in enumerate(stock_list):
        if stock.symbol == symbol:
            confirm = input(f"Are you sure you want to delete {symbol}? (Y/N): ").upper()
            if confirm == "Y":
                del stock_list[i]
                print(f"{symbol} deleted.")
            else:
                print("Delete cancelled.")
            input("Press Enter to Continue")
            return

    print("*** Stock not found ***")
    input("Press Enter to Continue")


def list_stocks(stock_list):
    clear_screen()
    print("List of Stocks ---")
    if len(stock_list) == 0:
        print("No stocks in list.")
    else:
        for stock in stock_list:
            print(f"{stock.symbol:5}  {stock.name:20}  Shares: {stock.shares}")
    input("Press Enter to Continue")

def add_stock_data(stock_list):
    clear_screen()
    print("Add Daily Stock Data ---")
    if len(stock_list) == 0:
        print("*** No stocks in list. Add a stock first. ***")
        input("Press Enter to Continue")
        return

    symbol = input("Enter Ticker Symbol: ").upper().strip()
    for stock in stock_list:
        if stock.symbol == symbol:
            date_str = input("Enter Date (MM/DD/YY): ")
            try:
                date_val = datetime.strptime(date_str, "%m/%d/%y")
                close = float(input("Enter Closing Price: "))
                volume = float(input("Enter Volume: "))
            except ValueError:
                print("*** Invalid number or date format ***")
                input("Press Enter to Continue")
                return

            daily = DailyData(date_val, close, volume)
            stock.add_data(daily)
            sortDailyData(stock)
            print("Daily data added.")
            input("Press Enter to Continue")
            return

    print("*** Stock not found ***")
    input("Press Enter to Continue")


def display_report(stock_list):
    clear_screen()
    print("Stock Report ---")
    if len(stock_list) == 0:
        print("No stocks in list.")
        input("Press Enter to Continue")
        return

    for stock in stock_list:
        print(f"\n{stock.symbol} - {stock.name}")
        print(f"Shares: {stock.shares}")
        if len(stock.DataList) == 0:
            print("  No price history.")
        else:
            closes = [d.close for d in stock.DataList]
            volumes = [d.volume for d in stock.DataList]
            num_days = len(stock.DataList)
            print(f"  Days of Data: {num_days}")
            print(f"  Min Close:     {min(closes):0.2f}")
            print(f"  Max Close:     {max(closes):0.2f}")
            print(f"  Avg Close:     {sum(closes) / num_days:0.2f}")
            print(f"  Total Volume:  {sum(volumes):0.0f}")

    input("Press Enter to Continue")

def display_chart(stock_list):
    clear_screen()
    if len(stock_list) == 0:
        print("*** No stocks in list ***")
        input("Press Enter to Continue")
        return

    print("Display Stock Chart ---")
    print("Stock List: [", end="")
    for i, stock in enumerate(stock_list):
        if i > 0:
            print(", ", end="")
        print(stock.symbol, end="")
    print("]")

    symbol = input("Enter Ticker Symbol to Chart: ").upper().strip()
    display_stock_chart(stock_list, symbol)
    input("Press Enter to Continue")


def manage_data(stock_list):
    option = ""
    while option != "0":
        clear_screen()
        print("Manage Data ---")
        print("1 - Save Data to Database")
        print("2 - Load Data from Database")
        print("3 - Retrieve Data from Web")
        print("4 - Import from CSV File")
        print("0 - Exit Manage Data")
        option = input("Enter Menu Option: ")

        while option not in ["1", "2", "3", "4", "0"]:
            clear_screen()
            print("*** Invalid Option - Try again ***")
            print("Manage Data ---")
            print("1 - Save Data to Database")
            print("2 - Load Data from Database")
            print("3 - Retrieve Data from Web")
            print("4 - Import from CSV File")
            print("0 - Exit Manage Data")
            option = input("Enter Menu Option: ")

        if option == "1":
            stock_data.save_stock_data(stock_list)
            print("---- Data Saved to Database ----")
            input("Press Enter to Continue")
        elif option == "2":
            stock_data.load_stock_data(stock_list)
            print("---- Data Loaded from Database ----")
            input("Press Enter to Continue")
        elif option == "3":
            retrieve_from_web(stock_list)
        elif option == "4":
            import_csv(stock_list)
        else:
            print("Returning to Main Menu")


def retrieve_from_web(stock_list):
    clear_screen()
    print("Retrieve Stock Data from Yahoo! Finance ---")
    print("This will retrieve data for all stocks in your stock list.")
    print("Enter dates in the format MM/DD/YY.")
    date_from = input("Enter starting date (MM/DD/YY): ")
    date_to = input("Enter ending date (MM/DD/YY): ")

    try:
        record_count = stock_data.retrieve_stock_web(date_from, date_to, stock_list)
        print(f"Records Retrieved: {record_count}")
    except RuntimeWarning as err:
        print("*** ERROR:", err)
    except Exception as e:
        print("*** ERROR retrieving data:", e)

    input("Press Enter to Continue")


def import_csv(stock_list):
    clear_screen()
    print("Import Stock History From CSV File ---")
    print("This will import data for a single stock from a Yahoo! Finance CSV file.")

    if len(stock_list) == 0:
        print("*** No stocks in list. Add a stock first. ***")
        input("Press Enter to Continue")
        return

    symbol = input("Enter Ticker Symbol: ").upper().strip()
    filename = input("Enter CSV Filename (with full path): ").strip()

    if filename == "":
        print("No file name entered. Import cancelled.")
    else:
        try:
            stock_data.import_stock_web_csv(stock_list, symbol, filename)
            print(f"Import Complete for {symbol}.")
        except FileNotFoundError:
            print("*** ERROR: File not found. ***")
        except Exception as e:
            print("*** ERROR importing CSV:", e)

    input("Press Enter to Continue")


def main():
    if not path.exists("stocks.db"):
        stock_data.create_database()
    stock_list = []
    main_menu(stock_list)

if __name__ == "__main__":
    main()
