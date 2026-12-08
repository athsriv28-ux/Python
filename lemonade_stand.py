def greet_customer():
    print("Welcome to the lemonade stand!")
    print("Fresh lemonade, made just for you.")
greet_customer()

price_per_cup = float(input("Enter the price per cup($): "))
cups_sold = int(input("Enter the number of cups sold: "))

def calculate_total(price, cups):
    total = price * cups
    return total
total_cost = calculate_total(price_per_cup, cups_sold)

rounded_total = round(total_cost, 2)
print("Total Cost: ", rounded_total)

amount_paid = float(input("Enter the amount paid by customer($): "))

def calculate_change(paid, total):
    change = paid - total
    return change

change_due = calculate_change(amount_paid, rounded_total)
rounded_change = round(change_due, 2)

def thankyou_message(cups):
    if cups >= 5:
        return("Wow! Big order. Thanyou for you support.")
    else:
        return("Thanks for stopping by the stand.")

closing_message = thankyou_message(cups_sold)

print("")
print("< Lemonade Stand Receipt >")
print("Price per cup: ", price_per_cup)
print("Cups sold: ", cups_sold)
print("Total cost: ", rounded_total)
print("Amount paid: ", amount_paid)
print("Change due: ", rounded_change)
print(closing_message)
print("=====================================")



    



