recorded_data=[]
n=int(input("enter how many days expense result you want: "))
for i in range(n):
    d={}
    date=input("Enter the date: ")
    category=input("Enter the category: ")
    amount=float(input("Enter the amount: "))
    d["Date"]=date
    d["Category"]=category
    d["Amount"]=amount
    recorded_data.append(d)

category_total={}
for i in recorded_data:
    category=i["Category"]
    amount=i["Amount"]
    if category in category_total:
        category_total["category"]+=amount
    else:
        category_total["category"]=amount

Total_expense=sum(category_total.values())

max_category=max(category_total,key=category_total.get)
min_category=min(category_total,key=category_total.get)

print("The total expense is",Total_expense)
print("Highest spending:")
print(max_category)
print("Lowest spending:")
print(min_category)








