# Author: Ian Kipchirchir Koech
# File: pizza_order_cost.py
# Description:
# This program calculates the total cost of a pizza order
# based on pizza size, number of toppings, and delivery distance.

# ---- User Input Section ----
pizza_size = input("Enter pizza size (small or large): ").lower()
toppings = int(input("Enter number of toppings: "))
distance = int(input("Enter delivery distance in miles: "))

# ---- Determine Base Price ----
if pizza_size == "small":
    base_price = 8
elif pizza_size == "large":
    base_price = 12
else:
    print("Invalid pizza size entered.")
    exit()

# ---- Calculate Topping Cost ----
topping_cost = toppings * 1

# ---- Calculate Delivery Fee ----
if distance == 0:
    delivery_fee = 0
elif distance <= 5:
    delivery_fee = 2
else:
    delivery_fee = 2 + (distance - 5)

# ---- Calculate Total Cost ----
total_cost = base_price + topping_cost + delivery_fee

# ---- Display Result ----
print(f"\nTotal cost of your pizza order is: ${total_cost}")
