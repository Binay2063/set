inventory = {"item1": 5}
restricted_zones = {"item2"}

target = "item1"

if target not in restricted_zones:
    if target in inventory and inventory[target] > 0:
        print("dispatch item")
    else:
        print("stock error")
else:
    print("invalid zone")