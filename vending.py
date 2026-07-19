#==============================MAKING A MENU===============================================
def show_menu():
    print(" ")
    print("============== VENDING MACHINE ==============")
    print(" ")

    print("Chips - 4 AED")
    print("1 - Cheetos")
    print("2 - Takis")
    print("3 - Pringles")
    print(" ")

    print("Candy - 2 AED")
    print("4 - POLO")
    print("5 - Skittles")
    print("6 - Sour Candy")
    print(" ")

    print("Soda - 3 AED")
    print("7 - Coca Cola")
    print("8 - Fanta")
    print("9 - Sprite")
    print("10 - 7 Up")
    print(" ")

    print("Gummies - 4 AED")
    print("11 - Cola Gummies")
    print("12 - Peach Gummies")
    print("13 - Gummy Worms")
    print("14 - Mix Gummies")
    print(" ")

    print("Chocolate - 5 AED")
    print("15 - Galaxy")
    print("16 - Twix")
    print("17 - Kinder")
    print("18 - Milky Way")
    print(" ")


#===================================PAYMENT AND ORDERING======================================

# Prices
Chips_price = 4
Candy_price = 2
Soda_price = 3
Gummies_price = 4
Chocolate_price = 5

# Item groups
Chips = [1, 2, 3]
Candy = [4, 5, 6]
Soda = [7, 8, 9, 10]
Gummies = [11, 12, 13, 14]
Chocolate = [15, 16, 17, 18]

# Item names
items = {
    1: "Cheetos",
    2: "Takis",
    3: "Pringles",
    4: "POLO",
    5: "Skittles",
    6: "Sour Candy",
    7: "Coca Cola",
    8: "Fanta",
    9: "Sprite",
    10: "7 Up",
    11: "Cola Gummies",
    12: "Peach Gummies",
    13: "Gummy Worms",
    14: "Mix Gummies",
    15: "Galaxy",
    16: "Twix",
    17: "Kinder",
    18: "Milky Way"
}

while True:

    show_menu()

    #===========================================INPUT FROM USER======================================================

    try:
        money = int(input("Please insert money here (AED): "))
        choice = int(input("Please choose your item (enter code): "))
        print(" ")
    except ValueError:
        print("Error! Please enter numbers only.\n")
        continue

    #======================================== ITEM CHOICE CONFIRMATION =============================================

    if choice in Chips:
        price = Chips_price

    elif choice in Candy:
        price = Candy_price

    elif choice in Soda:
        price = Soda_price

    elif choice in Gummies:
        price = Gummies_price

    elif choice in Chocolate:
        price = Chocolate_price

    else:
        print("Error! Please choose a valid item number.\n")
        continue

    print(f"You chose: {items[choice]}")
    print(f"Price: {price} AED")

    #===================================== PAYMENT CHECK =============================================

    if money >= price:
        print("Payment accepted.")
        print("Please take your order.")

        if money > price:
            change = money - price
            print(f"Your change is: {change} AED")

        print("Enjoy your item!\n")
        break

    else:
        needed = price - money
        print("Insufficient money.")
        print(f"You need {needed} AED more.\n")