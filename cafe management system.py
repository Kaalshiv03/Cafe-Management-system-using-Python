#cafe management system 
menu ={
    "burger" : 150,
    "pizza": 200,
    "salad": 100,
    "cofee": 80,
    "pasta": 100,
}
print("Welcome to Ram restaurant")
print("burger = Rs.150\npizza = Rs.200\nsalad = Rs.100\ncofee = Rs.80\npasta = Rs.100")
cost = 0


item_1 = input("which item do you want to order? ")
if item_1 in menu:
    cost += menu[item_1]
    print("you ordered",item_1)
else:
    print("The item you ordered is not available, please order another item")    

a = input("do you want to order another item (yes/No): ")
if (a == "yes"):
    item_2 = input(("which item do you want to order? "))
    if item_2 in menu:
        cost += menu[item_2]
        print("you ordered ",item_2)
    else:
        print("The item your ordered is not available, please order another item")
print("The total amount is ",cost)  
print("Enjoy your food")
