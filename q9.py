ram_items = {"apple", "banana"}
laxman_items = {"grape", "orange"}

if ram_items.isdisjoint(laxman_items):
    print("they picked completely different items")
else:
    print("they have some common items")