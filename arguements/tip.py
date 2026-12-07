def totcalc(bill, tip):
    total = bill * (1 + 0.01 * tip)
    total = round(total, 2)
    print (f"please pay ${total}")
bill = float(input('enter your bill :'))
totcalc (bill, 20)
