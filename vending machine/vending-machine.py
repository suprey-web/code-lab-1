#list of items in the machine 
item_codes = ["A1", "A2", "A3", "B1", "B2", "B3", "C1", "C2", "D1", "D2"]
item_names = ["Espresso", "Cappuccino", "Hot Chocolate", "Cola", "Lemonade", "Water", "Chocolate Bar", "Kit Kat", "Crisps", "Popcorn"]
item_prices = [1.50, 1.80, 1.70, 1.20, 1.10, 0.80, 1.00, 0.90, 0.90, 1.00]
item_stock = [5, 5, 5, 8, 8, 10, 7, 7, 8, 6]

#display the menu 
def show_menu():
    print("==========================")
    print("   VENDING MACHINE MENU   ")
    print("==========================")
    print(f"{'CODE':<6} {'ITEM':<20} {'PRICE':>7}")
    print("-------------------------------------")
    for i in range(len(item_codes)):
        if item_stock[i] > 0:
            print(f"{item_codes[i]:<6} {item_names[i]:<20} {'£'+format(item_prices[i], '.2f'):>7}")
        else:
            print(f"{item_codes[i]:<6} {item_names[i]:<20} {'OUT':>7}")
    print("==========================")

#ask money from the user
def get_money():
    print("Please insert money.")
    print("Enter amount in pence (e.g. 100 for £1, 50 for 50p)")
    print("Type 'done' when finished")

    total = 0.0
    while True:
        coin = input("Insert coin: ")
        if coin == "done":
            break
        elif coin == "200":
            total = total + 2.00
            print("Added £2.00")
        elif coin == "100":
            total = total + 1.00
            print("Added £1.00")
        elif coin == "50":
            total = total + 0.50
            print("Added 50p")
        elif coin == "20":
            total = total + 0.20
            print("Added 20p")
        elif coin == "10":
            total = total + 0.10
            print("Added 10p")
        elif coin == "5":
            total = total + 0.05
            print("Added 5p")
        else:
            print("Sorry, that coin is not accepted.")

    return round(total, 2)

#give change back to the user
def give_change(change):
    print("Change: £" + str(round(change, 2)))
    remaining = change

    if remaining >= 2.00:
        num = int(remaining / 2.00)
        print(str(num) + " x £2 coin")
        remaining = round(remaining - (num * 2.00), 2)
    if remaining >= 1.00:
        num = int(remaining / 1.00)
        print(str(num) + " x £1 coin")
        remaining = round(remaining - (num * 1.00), 2)
    if remaining >= 0.50:
        num = int(remaining / 0.50)
        print(str(num) + " x 50p coin")
        remaining = round(remaining - (num * 0.50), 2)
    if remaining >= 0.20:
        num = int(remaining / 0.20)
        print(str(num) + " x 20p coin")
        remaining = round(remaining - (num * 0.20), 2)
    if remaining >= 0.10:
        num = int(remaining / 0.10)
        print(str(num) + " x 10p coin")
        remaining = round(remaining - (num * 0.10), 2)
    if remaining >= 0.05:
        num = int(remaining / 0.05)
        print(str(num) + " x 5p coin")
        remaining = round(remaining - (num * 0.05), 2)

#real work starts here
print("Welcome to the Vending Machine!")

running = True
while running:
    show_menu()

    code = input("Enter item code: ").upper()

    if code not in item_codes:
        print("Invalid code. Please try again.")

    else:
        index = item_codes.index(code)

        if item_stock[index] == 0:
            print("Sorry, that item is out of stock.")

        else:
            price = item_prices[index]
            name = item_names[index]
            print("You selected: " + name + " - £" + str(price))

            money = get_money()

            if money < price:
                print("Not enough money. Returning £" + str(money))

            else:
                print("Dispensing " + name + "...")
                print("Please collect your item.")

                item_stock[index] = item_stock[index] - 1

                change = round(money - price, 2)
                if change > 0:
                    give_change(change)
                else:
                    print("No change.")

    #is it all they wanna buy
    again = input("Would you like to buy something else? (yes/no): ")
    if again != "yes":
        running = False

print("Thank you for using the vending machine. Have a Beautiful Day!")
