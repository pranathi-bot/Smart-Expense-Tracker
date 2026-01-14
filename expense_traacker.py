import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import os
if os.path.exists("expenses.cv"):
    df=pd.read_csv("expenses.csv")
else:
    df=pd.DataFrame(columns=["Date","Category","Amount"])
categories={1:"Food",2:"Travel",3:"Shopping",4:"Bills",5:"Others"}

def choose_category():
    print("\nSelect Category:")
    for key, value in categories.items():
        print(f"{key}.{value}")
    choice=int(input("Enter choice (1-5):"))
    if choice in categories:
        return categories[choice]
    else:
        print("Invalid choice.Category set to 'Others'.")
        return "Others"

def add_expenses():
    date=input("Enter date(YYYY-MM-DD):")
    category=choose_category()
    amount=float(input("Enter amount:"))
    global df
    new_data={
        "Date":date,
        "Category":category,
        "Amount":amount
    }
    df=pd.concat([df,pd.DataFrame([new_data])],ignore_index=True)
    df.to_csv("expenses.csv",index=False)
    print("Expenses added successfully.")
   

def summary():
    global df
    if df.empty:
        print("No data available.")
        return
    total=df['Amount'].sum()
    print("\n Toatal Expenses:",total)
    print("\nCategory-wise Expenses:")
    category_sum=df.groupby('Category')['Amount'].sum()
    print("\n Category-wise Expenses:")
    
    print(category_sum)


def visualize():
    if df.empty:
        print("No data to visualize.")
        return
    df.groupby('Category')['Amount'].sum().plot(kind='bar')
    plt.xlabel("Category")
    plt.ylabel("Amount")
    plt.title("Expenses by Category")
    plt.show()

def date_wise_expenses():
    global df
    if df.empty:
        print("No data available.")
        return
    df['Date']=pd.to_datetime(df['Date'])
    date_sum=df.groupby(df['Date'].dt.date)['Amount'].sum()
    print("\n Date-wise Expenditure:")
    for date, amount in date_sum.items():
        print(date,":",amount)

def month_wise_expenses():
    global df
    if df.empty:
        print("No data available.")
        return
    df['Date']=pd.to_datetime(df['Date'])
    month_sum=df.groupby(df['Date'].dt.to_period('M'))['Amount'].sum()
    print("\nMonth-wise Expenditure:")
    for month, amount in month_sum.items():
        print(month,":",amount)

while True:
    print("\n--- Smart Expense Tracker---")
    print("1.Add Expenses")
    print("2.View Summary")
    print("3.Visualize Expenses")
    print("4.Date-wise Expenditure")
    print("5.Month-wise Expenditure")
    print("6.Exit")
    choice=input("Enter choice:")
    if choice=="1":
        add_expenses()
    elif choice=="2":
        summary()
    elif choice=="3":
        visualize()
    elif choice=="4":
        date_wise_expenses()
    elif choice=="5":
        month_wise_expenses()
    elif choice=="6":
        print("Thank you for using smart Expense Tracker.")
        break
    else:
        print("Invalid Option")

