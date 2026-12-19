# Input variables
product_type = "Dairy"  
day_of_week = "Wednesday"
if product_type in "fruits" and day_of_week in "Monday" :
    print("10% discount on Fruits today!")
elif product_type in "Vegetables"and day_of_week in "Tuesday" :
    print("15% discount on Vegetables today!")
elif product_type in "Dairy" and day_of_week in "Wednesday":
    print("20% discount on Dairy today!")
elif product_type in "Other":
    print("No discount available.")
else:
    print("No special discounts today.")