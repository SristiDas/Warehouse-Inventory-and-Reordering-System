stock = int(input("Enter current stock: "))
minimum = int(input("Enter minimum stock level: "))
maximum = int(input("Enter maximum storage capacity: "))
demand = float(input("Enter daily average demand: "))
delivery_days = int(input("Enter supplier delivery days: "))

# Input validation
if stock < 0 or minimum < 0 or maximum <= 0 or demand < 0 or delivery_days < 0:
    print("Invalid input")

elif minimum > maximum:
    print("Invalid stock limits")

elif stock > maximum:
    print("Warning: Current stock exceeds storage capacity")

else:
    # Stock classification
    if stock == 0:
        print("Stock Status: Out of stock")

    elif stock < minimum:
        print("Stock Status: Low stock")

    elif stock <= maximum:
        print("Stock Status: Normal stock")

    else:
        print("Stock Status: Overstocked")

    # Reorder calculation
    if stock < minimum:
        reorder_quantity = maximum - stock
        print("Reorder quantity:", reorder_quantity)

    # Supplier delivery check
    if delivery_days > 7:
        required_stock = demand * delivery_days

        print("Stock required during delivery:", required_stock)

        if stock < required_stock:
            print("EMERGENCY REORDER RECOMMENDED")
            shortage = required_stock - stock
            print("Estimated shortage:", shortage)
        else:
            print("Current stock can satisfy demand during delivery")


print()
