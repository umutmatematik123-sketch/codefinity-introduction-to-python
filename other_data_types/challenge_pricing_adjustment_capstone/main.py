grocery_inventory = {
    "Milk": ("Dairy", 3.50, 28),
    "Eggs": ("Dairy", 5.50, 30),
    "Bread": ("Bakery", 2.99, 15),
    "Apples": ("Produce", 1.50, 50),
}
milk_stock=grocery_inventory["Milk"][2]
if grocery_inventory["Eggs"][1]>5:
    grocery_inventory["Eggs"][1]==4.50
    print("Eggs are too expensive, reducing the price by $1.")
else:
    print("The price of Eggs is reasonable.")
grocery_inventory["Tomatoes"]= ("Produce", 1.20,30)
print("Inventory after adding Tomatoes:", grocery_inventory)
if milk_stock<10:
    grocery_inventory["Milk"][2]==28
    print("Milk needs to be restocked. Increasing stock by 20 units.")
else:
    print("Milk has sufficient stock.")
if grocery_inventory["Apples"][1]>2:
    grocery_inventory.pop["Apples"]
    print("Apples removed from inventory due to high price.")
print("Updated inventory:",grocery_inventory)