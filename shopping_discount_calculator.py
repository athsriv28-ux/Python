print("< Shopping Discount Calculator >")

valid = False

while not valid:
    try:
        bill = float(input("\nEnter your bill($): "))
        discount = float(input("Enter discount percentage(%): "))
        people = int(input("Enter the number of people: "))
    
        discounted_price = bill - (bill / 100 * discount)
        rounded_price = round(discounted_price, 2)
        per_person = rounded_price / people
    
    except ValueError:
        print("Please enter numbers only. Try again.")
        continue
    except ZeroDivisionError:
        print("Number of people cannot be 0. Please try again.")
        continue
    except:
        print("Please try again.")
        continue
    else:
        print("\n=== Recipt ===")
        print("\nFinal bill: ", rounded_price)
        print("Each person pays: ", per_person)
        break
    finally:
        print("Attempt Finished")
        print("============================================")

valid = True