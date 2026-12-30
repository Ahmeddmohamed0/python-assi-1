import math

def total(sales):
    return sum(sales)

def average(sales):
    return sum(sales) / len(sales)

def maximum(sales):
    return max(sales)

def minimum(sales):
    return min(sales)

sales = []
days ={}

while True:
    try:
        amount = float(input("Enter sales: "))
    except ValueError:
        print("Enter a Number")
        continue
    if amount < 0:
        break

    sales.append(amount)
    days[len(sales)] = amount

    if len(sales) == 0:
        print("NO SALES")
    else:
     print(f"Sales by day: {days}")
    print(f"Total = {total(sales)}")
    print(f"Average = {average(sales)}")
    print(f"Maximum = {maximum(sales)}")
    print(f"Minimum = {minimum(sales)}")




