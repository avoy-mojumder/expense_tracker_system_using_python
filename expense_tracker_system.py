import json
from datetime import datetime

try:
    with open("expenses.json", "r") as file:
        recorded_data = json.load(file)
except (FileNotFoundError, json.JSONDecodeError):
    recorded_data = []

while True:
    d = {}
    while True:
        try:
            date = input("Enter the date (DD-MM-YYYY) or type 'exit': ").strip()
            if date.lower() == "exit":
                break
            datetime.strptime(date, "%d-%m-%Y")
            d["Date"] = date
            break
        except ValueError:
            print("Enter a valid date")

    if date.lower() == "exit":
        break

    category = input("Enter the category: ").strip().lower()
    d["Category"] = category

    note = input("Enter a description/note: ").strip()
    d["Note"] = note

    payment_method = input("Enter payment method: ").strip().lower()
    d["Payment_method"] = payment_method

    merchant = input("Enter merchant/shop name: ").strip().lower()
    d["Merchant"] = merchant

    purchase_type = input("Enter purchase type (online/offline): ").strip().lower()
    d["Purchase_Type"] = purchase_type

    while True:
        try:
            amount = float(input("Enter the amount: "))
            d["Amount"] = amount
            break
        except ValueError:
            print("Enter a valid amount like 100, 11.20")

    recorded_data.append(d)

if recorded_data:
    with open("expenses.json", "w") as file:
        json.dump(recorded_data, file, indent=4)

filtered_data = []

if recorded_data:
    choice = input("Enter choice (1 for All-Time, 2 for Custom Date Range): ").strip()

    if choice == "2":
        while True:
            try:
                start_str = input("Enter Start Date (DD-MM-YYYY): ").strip()
                end_str = input("Enter End Date (DD-MM-YYYY): ").strip()

                start_date = datetime.strptime(start_str, "%d-%m-%Y")
                end_date = datetime.strptime(end_str, "%d-%m-%Y")
                break
            except ValueError:
                print("Invalid date format! Please use DD-MM-YYYY.")

        for i in recorded_data:
            current_date = datetime.strptime(i["Date"], "%d-%m-%Y")
            if start_date <= current_date <= end_date:
                filtered_data.append(i)
    else:
        filtered_data = recorded_data

if filtered_data:
    total_expense = 0
    for i in filtered_data:
        total_expense += i["Amount"]
    print("Your total spending amount is:", total_expense, "$")

    c = {}
    for i in filtered_data:
        category = i["Category"]
        amount = i["Amount"]
        if category not in c:
            c[category] = amount
        else:
            c[category] += amount

    for category, total in c.items():
        print("In", category, "your total expense is:", total, "$")

    if c:
        max_category = max(c, key=c.get)
        print("Your highest expense is in:", max_category, "and the amount is:", c[max_category], "$")
        min_category = min(c, key=c.get)
        print("Your lowest expense is in:", min_category, "and the amount is:", c[min_category], "$")
    else:
        print("No expenses recorded yet!")

    if total_expense > 0:
        for category, total in c.items():
            percentage = (total / total_expense) * 100
            print("In", category, "you spent", round(percentage, 2), "% of total expense")

    freq = {}
    for i in filtered_data:
        cat = i["Category"]
        if cat not in freq:
            freq[cat] = 1
        else:
            freq[cat] += 1

    if freq:
        most_frequent_cat = max(freq, key=freq.get)
        print("Most frequent spending category is:", most_frequent_cat, "and you spent there", freq[most_frequent_cat],
              "times")

    date_totals = {}
    for i in filtered_data:
        date = i["Date"]
        amount = i["Amount"]
        if date not in date_totals:
            date_totals[date] = amount
        else:
            date_totals[date] += amount

    if date_totals:
        peak_day = max(date_totals, key=date_totals.get)
        print("Your peak spending day was:", peak_day, "with a total of:", date_totals[peak_day], "$")

    type_expense = {"online": 0, "offline": 0}
    for i in filtered_data:
        p_type = i["Purchase_Type"]
        if p_type in type_expense:
            type_expense[p_type] += i["Amount"]

    print("Online Expense:", type_expense["online"], "$")
    print("Offline Expense:", type_expense["offline"], "$")

    if type_expense["online"] > type_expense["offline"]:
        print("Higher volume of spending occurred Online.")
    elif type_expense["offline"] > type_expense["online"]:
        print("Higher volume of spending occurred Offline.")
    else:
        print("Spending is equally distributed between Online and Offline channels.")

    payment_expense = {"cash": 0, "card": 0}
    for i in filtered_data:
        method = i["Payment_method"]
        if method in payment_expense:
            payment_expense[method] += i["Amount"]

    print("Cash Expense:", payment_expense["cash"], "$")
    print("Card Expense:", payment_expense["card"], "$")

    if payment_expense["cash"] > payment_expense["card"]:
        print("Most payments were settled via Cash.")
    elif payment_expense["card"] > payment_expense["cash"]:
        print("Most payments were settled via Card.")
    else:
        print("Payment volume is equally split between Cash and Card.")

    merchant_totals = {}
    for i in filtered_data:
        merch = i["Merchant"]
        amount = i["Amount"]
        if merch not in merchant_totals:
            merchant_totals[merch] = amount
        else:
            merchant_totals[merch] += amount

    if merchant_totals:
        top_merchant = max(merchant_totals, key=merchant_totals.get)
        print("Highest spending merchant is:", top_merchant, "with a total of:", merchant_totals[top_merchant], "$")

else:
    print("No expense data found.")








