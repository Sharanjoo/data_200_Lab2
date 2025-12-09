from datetime import datetime
from os import path
from tkinter import *
from tkinter import ttk
from tkinter import messagebox, simpledialog, filedialog
import csv
import stock_data
from stock_class import Stock, DailyData
from utilities import clear_screen, display_stock_chart, sortStocks, sortDailyData


class StockApp:
    def __init__(self):
        self.stock_list = []

        if path.exists("stocks.db") is False:
            stock_data.create_database()

        self.root = Tk()
        self.root.title("Sharan's Stock Manager") 

        self.menubar = Menu(self.root)

        self.filemenu = Menu(self.menubar, tearoff=0)
        self.filemenu.add_command(label="Load Data", command=self.load)
        self.filemenu.add_command(label="Save Data", command=self.save)
        self.filemenu.add_separator()
        self.filemenu.add_command(label="Exit", command=self.root.quit)
        self.menubar.add_cascade(label="File", menu=self.filemenu)

        self.webmenu = Menu(self.menubar, tearoff=0)
        self.webmenu.add_command(
            label="Scrape Data from Yahoo! Finance...",
            command=self.scrape_web_data,
        )
        self.webmenu.add_command(
            label="Import CSV from Yahoo! Finance...",
            command=self.importCSV_web_data,
        )
        self.menubar.add_cascade(label="Web", menu=self.webmenu)

        self.chartmenu = Menu(self.menubar, tearoff=0)
        self.chartmenu.add_command(label="Display Stock Chart", command=self.display_chart)
        self.menubar.add_cascade(label="Chart", menu=self.chartmenu)

        self.root.config(menu=self.menubar)

        self.headingLabel = Label(self.root, text="No Stock Selected", font=("Arial", 14))
        self.headingLabel.grid(row=0, column=0, columnspan=2, padx=10, pady=10, sticky="w")

        leftFrame = Frame(self.root)
        leftFrame.grid(row=1, column=0, padx=10, pady=10, sticky="nsw")

        rightFrame = Frame(self.root)
        rightFrame.grid(row=1, column=1, padx=10, pady=10, sticky="nsew")

        self.root.grid_columnconfigure(1, weight=1)
        self.root.grid_rowconfigure(1, weight=1)

        Label(leftFrame, text="Tracked Stocks").pack(anchor="w")

        self.stockList = Listbox(leftFrame, height=10)
        self.stockList.pack(fill=BOTH, expand=True)
        self.stockList.bind("<<ListboxSelect>>", self.update_data)

        addFrame = LabelFrame(leftFrame, text="Add New Stock")
        addFrame.pack(fill="x", pady=5)

        Label(addFrame, text="Symbol:").grid(row=0, column=0, sticky="e")
        self.addSymbolEntry = Entry(addFrame, width=10)
        self.addSymbolEntry.grid(row=0, column=1, padx=2, pady=2)

        Label(addFrame, text="Name:").grid(row=1, column=0, sticky="e")
        self.addNameEntry = Entry(addFrame, width=15)
        self.addNameEntry.grid(row=1, column=1, padx=2, pady=2)

        Label(addFrame, text="Shares:").grid(row=2, column=0, sticky="e")
        self.addSharesEntry = Entry(addFrame, width=10)
        self.addSharesEntry.grid(row=2, column=1, padx=2, pady=2)

        Button(addFrame, text="Add Stock", command=self.add_stock).grid(
            row=3, column=0, columnspan=2, pady=4
        )
        updateFrame = LabelFrame(leftFrame, text="Update Shares")
        updateFrame.pack(fill="x", pady=5)

        Label(updateFrame, text="Shares:").grid(row=0, column=0, sticky="e")
        self.updateSharesEntry = Entry(updateFrame, width=10)
        self.updateSharesEntry.grid(row=0, column=1, padx=2, pady=2)

        Button(updateFrame, text="Buy", command=self.buy_shares).grid(
            row=1, column=0, padx=2, pady=2, sticky="ew"
        )
        Button(updateFrame, text="Sell", command=self.sell_shares).grid(
            row=1, column=1, padx=2, pady=2, sticky="ew"
        )

        Button(leftFrame, text="Delete Stock", command=self.delete_stock).pack(
            fill="x", pady=5
        )

        self.tabControl = ttk.Notebook(rightFrame)

        self.historyTab = Frame(self.tabControl)
        self.reportTab = Frame(self.tabControl)

        self.tabControl.add(self.historyTab, text="History")
        self.tabControl.add(self.reportTab, text="Report")
        self.tabControl.pack(fill=BOTH, expand=True)

        self.dailyDataList = Text(self.historyTab, width=50, height=20)
        self.dailyDataList.pack(fill=BOTH, expand=True)

        self.stockReport = Text(self.reportTab, width=50, height=20)
        self.stockReport.pack(fill=BOTH, expand=True)

        self.root.mainloop()

    def load(self):
        self.stockList.delete(0, END)
        self.stock_list.clear()
        stock_data.load_stock_data(self.stock_list)
        sortStocks(self.stock_list)
        for stock in self.stock_list:
            self.stockList.insert(END, stock.symbol)
        messagebox.showinfo("Load Data", "Data Loaded")

    def save(self):
        stock_data.save_stock_data(self.stock_list)
        messagebox.showinfo("Save Data", "Data Saved")

    def update_data(self, evt):
        if not self.stockList.curselection():
            return
        self.display_stock_data()

    def display_stock_data(self):
        if not self.stockList.curselection():
            return

        symbol = self.stockList.get(self.stockList.curselection())
        for stock in self.stock_list:
            if stock.symbol == symbol:
                self.headingLabel["text"] = stock.name + " - " + str(stock.shares) + " Shares"
                self.dailyDataList.delete("1.0", END)
                self.stockReport.delete("1.0", END)

                self.dailyDataList.insert(END, "- Date -   - Price -   - Volume -\n")
                self.dailyDataList.insert(END, "=================================\n")
                for daily_data in stock.DataList:
                    row = (
                        daily_data.date.strftime("%m/%d/%y")
                        + "   "
                        + "${:0,.2f}".format(daily_data.close)
                        + "   "
                        + str(daily_data.volume)
                        + "\n"
                    )
                    self.dailyDataList.insert(END, row)

                if stock.DataList:
                    closes = [d.close for d in stock.DataList]
                    volumes = [d.volume for d in stock.DataList]
                    num_days = len(stock.DataList)
                    min_price = min(closes)
                    max_price = max(closes)
                    avg_price = sum(closes) / num_days
                    total_volume = sum(volumes)

                    report_lines = [
                        f"Symbol: {stock.symbol}",
                        f"Name: {stock.name}",
                        f"Shares Owned: {stock.shares}",
                        f"Number of Trading Days: {num_days}",
                        f"Minimum Close Price: ${min_price:0,.2f}",
                        f"Maximum Close Price: ${max_price:0,.2f}",
                        f"Average Close Price: ${avg_price:0,.2f}",
                        f"Total Volume: {total_volume:,}",
                    ]
                    self.stockReport.insert(END, "\n".join(report_lines))

                break

    def add_stock(self):
        try:
            shares = float(str(self.addSharesEntry.get()))
        except ValueError:
            messagebox.showerror("Invalid Input", "Shares must be a number.")
            return

        symbol = self.addSymbolEntry.get().upper().strip()
        name = self.addNameEntry.get().strip()

        if not symbol or not name:
            messagebox.showerror("Invalid Input", "Symbol and Name are required.")
            return

        new_stock = Stock(symbol, name, shares)
        self.stock_list.append(new_stock)
        self.stockList.insert(END, symbol)

        self.addSymbolEntry.delete(0, END)
        self.addNameEntry.delete(0, END)
        self.addSharesEntry.delete(0, END)

    def buy_shares(self):
        if not self.stockList.curselection():
            messagebox.showerror("No Selection", "Select a stock first.")
            return
        try:
            qty = float(self.updateSharesEntry.get())
        except ValueError:
            messagebox.showerror("Invalid Input", "Shares must be a number.")
            return

        symbol = self.stockList.get(self.stockList.curselection())
        for stock in self.stock_list:
            if stock.symbol == symbol:
                stock.buy(qty)
                self.headingLabel["text"] = stock.name + " - " + str(stock.shares) + " Shares"
        messagebox.showinfo("Buy Shares", "Shares Purchased")
        self.updateSharesEntry.delete(0, END)

    def sell_shares(self):
        if not self.stockList.curselection():
            messagebox.showerror("No Selection", "Select a stock first.")
            return
        try:
            qty = float(self.updateSharesEntry.get())
        except ValueError:
            messagebox.showerror("Invalid Input", "Shares must be a number.")
            return

        symbol = self.stockList.get(self.stockList.curselection())
        for stock in self.stock_list:
            if stock.symbol == symbol:
                stock.sell(qty)
                self.headingLabel["text"] = stock.name + " - " + str(stock.shares) + " Shares"
        messagebox.showinfo("Sell Shares", "Shares Sold")
        self.updateSharesEntry.delete(0, END)

    def delete_stock(self):
        if not self.stockList.curselection():
            messagebox.showerror("No Selection", "Select a stock to delete.")
            return

        index = self.stockList.curselection()[0]
        symbol = self.stockList.get(index)

        confirm = messagebox.askyesno(
            "Delete Stock", f"Are you sure you want to delete {symbol}?"
        )
        if not confirm:
            return

        for i, stock in enumerate(self.stock_list):
            if stock.symbol == symbol:
                del self.stock_list[i]
                break

        self.stockList.delete(index)
        self.headingLabel["text"] = "No Stock Selected"
        self.dailyDataList.delete("1.0", END)
        self.stockReport.delete("1.0", END)

        messagebox.showinfo("Delete Stock", f"{symbol} deleted.")

    def scrape_web_data(self):
        dateFrom = simpledialog.askstring(
            "Starting Date", "Enter Starting Date (m/d/yy)"
        )
        dateTo = simpledialog.askstring(
            "Ending Date", "Enter Ending Date (m/d/yy)"
        )

        if dateFrom is None or dateTo is None:
            return 

        try:
            stock_data.retrieve_stock_web(dateFrom, dateTo, self.stock_list)
        except Exception:
            messagebox.showerror(
                "Cannot Get Data from Web", "Check Path for Chrome Driver"
            )
            return

        self.display_stock_data()
        messagebox.showinfo("Get Data From Web", "Data Retrieved")

    def importCSV_web_data(self):
        if not self.stockList.curselection():
            messagebox.showerror("No Selection", "Select a stock first.")
            return

        symbol = self.stockList.get(self.stockList.curselection())
        filename = filedialog.askopenfilename(
            title="Select " + symbol + " File to Import",
            filetypes=[("Yahoo Finance! CSV", "*.csv")],
        )
        if filename != "":
            stock_data.import_stock_web_csv(self.stock_list, symbol, filename)
            self.display_stock_data()
            messagebox.showinfo("Import Complete", symbol + " Import Complete")

    def display_chart(self):
        if not self.stockList.curselection():
            messagebox.showerror("No Selection", "Select a stock first.")
            return
        symbol = self.stockList.get(self.stockList.curselection())
        display_stock_chart(self.stock_list, symbol)


def main():
    app = StockApp()


if __name__ == "__main__":
    main()
