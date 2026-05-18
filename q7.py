banned_items = {"scissors","knife","lighter"}
baggage = float(input("enter the baggage weight:  "))
item = input("enter item name:  ").lower
if (not item in banned_items) and baggage <=7:
    print("bag allowed")
else:
    print("bag not allowed")
