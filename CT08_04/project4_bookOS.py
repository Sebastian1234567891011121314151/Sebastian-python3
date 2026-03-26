# Imports, List, Dictionary----------------------------------------------------------------------------
menu = {
    "notebook" : 2.50,
    "pencil" : 0.50,
    "pen" : 1.20,
    "ruler" : 1.50,
    "eraser" :0.50,
    "writing pad" :2.50,
    "glue" : 3.00,
    "calculator" : 35.00
}
order = {}
# GLOBAL variable--------------------------------------------------------------------------------------
wallet = 1000
previouscost=0
cost = 0
discount=0
discountper=""
# Function--------------------------------------------------------------------------------------------
def ask_for_order():
    global wallet
    global cost
    global discount
    global discountper
    global previouscost
    while True:
        item = input("What would you like to buy?").lower().strip()
        if item == "no more":
            if cost >= 500:
                cost *= 0.8
                discountper="20%"
            elif cost >= 200:
                cost *= 0.85
                discountper="15%"
            elif cost >= 50:
                cost *= 0.9
                discountper="10%"
            cost *= 1.09# GST
            discount=previouscost-cost
            print("----------------------")
            for item, inner in order.items():
                total=inner["Amount"]*inner["Price"]
                print(f"{item}: You Bought {inner['Amount']} {item}s which each costs ${inner['Price']:.2f} = ${total:.2f}")
            print(f"Your total is ${cost:.2f} after a ${discount} discount ({discountper}) + 9%GST")
            print("----------------------")
            print(f"You have ${wallet+discount:.2f} left.")
            break
        elif item in menu:# the code that didnt work below
            print(f"{item.title()} costs ${menu[item]:.2f}")
            confirm_order = input(f"Do you want to add {item} to your order?(y/n)")
            if confirm_order == "y":
                ask_amount=int(input(f"How many {item} would you like to order?"))
                if wallet >= menu[item]*ask_amount:
                    order[item]={"Amount": ask_amount,"Price":menu[item]}
                    cost += menu[item]*ask_amount
                    previouscost=cost
                    wallet -= menu[item]*ask_amount
                    print(f"You have ${wallet:.2f} remaining.")
                else:
                    print("You do not have enough money")
                    print(f"You have ${wallet:.2f}.")
            elif confirm_order =="n":
                print(f"{item} was not added to you order.")

        else:
            print(f"Sorry we don't have {item} in our store")
            continue
# Main Code----------------------------------------------------------------------------------------------
print("Welcome to the Bookshop")
print("Ordering System (BOS)!")

print("\nHere's our menu")
for item , price in menu.items():
    print(f"{item}:${price:.2f}")
#  Call function----------------------------------------------------------------------------------------

ask_for_order()





# What would you like to buy? Notebook
# Notebook costs $2.50.

# What would you like to buy? Chopsticks
# Sorry, we don’t have Chopsticks in our store.

# Do you want to add Notebook to your order? (y/n): y
# Notebook has been added to your order.

# Do you want to add Pencil to your order? (y/n): n
# Pencil was not added to your order.