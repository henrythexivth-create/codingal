def greet():
    print ('Hello customer!')
greet()
price = float(input('what is the price of each cup? :'))
cups = int(input('how many cups were sold? :'))
def money(price, cup):
    total = price * cup
    return total
cost = money(price, cups)
rounded = round(cost, 2)
print ('total :',rounded)
paid = float(input('enter the amount paid: '))
def calchange(paid, total):
    change = paid - total
    return change
changedue = calchange(paid, rounded)
changeround = round(changedue, 2)
print("here's your change: ",changeround)
def thank (cups):
    if cups >= 5:
        return 'thank you for your large order!'
    else:
        'thank you for stopping by the stand!'
you = thank(cups)
print('price per cup:',price)
print('cups sold:',cups)
print('total:', rounded)
print ('paid:',paid)
print('change:',changeround)
print (you)

