shopping_list = {"Milk", "Bread", "Eggs"}
brought = {"Bread", "Eggs"}

dif = shopping_list.difference(brought)
if dif:
    print(dif)
else:
    print("shopping complete")