def getbaseprice():
    print("Pizza Category (1.Normal, 2.Delux)")
    pc = int(input("Enter your choice [1 or 2]: "))

    print("Pizza Type (1.Veg, 2.Non-Veg)")
    pt = int(input("Enter your choice [1 or 2]: "))

    return 400


def getcheese():
    print("Do you want Cheese (1.Yes, 2.No)")
    ch = int(input("Enter your choice [1 or 2]: "))
    return 100 if ch == 1 else 0


def toppings():
    print("Do you want Toppings (1.Yes, 2.No)")
    tp = int(input("Enter your choice [1 or 2]: "))
    return 100 if tp == 1 else 0


def waterbottle():
    print("Do you want Water Bottle (1.Yes, 2.No)")
    wb = int(input("Enter your choice [1 or 2]: "))
    if wb == 1:
        qty = int(input("Enter water bottle quantity: "))
        return 20 * qty
    else:
        return 0


def ketchup():
    print("Do you want Ketchup (1.Yes, 2.No)")
    k = int(input("Enter your choice [1 or 2]: "))
    if k == 1:
        qty = int(input("How many packets: "))
        return 5 * qty
    else:
        return 0


def softdrinks():
    print("Do you want Soft Drinks (1.Yes, 2.No)")
    sd = int(input("Enter your choice [1 or 2]: "))
    if sd == 1:
        qty = int(input("Enter soft drink quantity: "))
        return 75 * qty
    else:
        return 0


def takeaway():
    print("Is it Take Away? (1.Yes, 2.No)")
    ta = int(input("Enter your choice [1 or 2]: "))
    return 20 if ta == 1 else 0


def calculatingbill():
    base = getbaseprice()
    cheese = getcheese()
    top = toppings()
    water = waterbottle()
    ketch = ketchup()
    soft = softdrinks()
    ta = takeaway()

    total = base + cheese + top + water + ketch + soft + ta
    gst = total *0.18
    net = total + gst

    print("\n------------------------------")
    print("** Pizza Bill Generator **")
    print("------------------------------")
    print("Base Price        =", base)
    print("Extra Cheese      =", cheese)
    print("Extra Toppings    =", top)
    print("Water Bottle      =", water)
    print("Ketchup Packets   =", ketch)
    print("Soft Drinks       =", soft)
    print("Take Away Charges =", ta)
    print("------------------------------")
    print("Total Cost        =", total)
    print("GST (18%)         =", gst)
    print("------------------------------")
    print("Net Amount Payable =", net)


calculatingbill()