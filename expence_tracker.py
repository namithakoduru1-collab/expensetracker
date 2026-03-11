import pandas as pd
import matplotlib.pyplot as plt
import os

file = "expenses.csv"

if not os.path.exists(file):
    df = pd.DataFrame(columns=["Date","Category","Amount"])
    df.to_csv(file,index=False)

def add_expense():
    date = input("Enter date (YYYY-MM-DD): ")
    category = input("Enter category: ")
    amount = float(input("Enter amount: "))

    df = pd.DataFrame([[date, category, amount]],
                      columns=["Date","Category","Amount"])

    df.to_csv(file, mode='a', header=False, index=False)

def summary():
    df = pd.read_csv(file)
    print(df.groupby("Category")["Amount"].sum())

def chart():
    df = pd.read_csv(file)
    df.groupby("Category")["Amount"].sum().plot(kind="bar")
    plt.show()

while True:
    print("\n1.Add Expense")
    print("2.Show Summary")
    print("3.Show Chart")
    print("4.Exit")

    choice = input("Choose: ")

    if choice == "1":
        add_expense()

    elif choice == "2":
        summary()

    elif choice == "3":
        chart()

    elif choice == "4":
        break