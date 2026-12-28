def totbill(bill, percent):
    total = bill * (1 + 0.1 * percent)
    total = round(total, 2)
    print(f"Please pay ${total}")
    return total
totbill(150, 20)
def seats(guests):
    '''this defines the seating arangements'''
    if guests == 0 or guests == 1:
        return 1
    else:
        return guests * seats(guests - 1)
print (seats.__doc__)
print("Seating arrangements for 1 guest:", seats(1))
print("Seating arrangements for 2 guests:", seats(2))
print("Seating arrangements for 3 guests:", seats(3))
print("Seating arrangements for 5 guests:", seats(5))