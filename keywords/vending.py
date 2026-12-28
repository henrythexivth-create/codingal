def calchange (paid, price):
    change = paid - price
    return change
price = 1
print ('please insert',price,'dollars')
print ('accepts 0.25, 1, 5, 10')
totalins = 0
coinsins = 0
while True:
    coin = int(input('accepts 0.25, 1, 5, 10 :'))
    if coin != 0.25 and coin != 1 and coin != 5 and coin != 10:
        print ('unaccepted bill')
        continue
    totalins += coin
    coinsins + 1
    print ('inserted $',totalins,' so far')
    if totalins >= price:
        print ('dispensing snack')
        rest = totalins - price
        break
change = calchange(rest, price)
if change == 0:
    pass
else:
    print ('$',change)

print ('item price:',price)
print ('coins inserted:',coinsins)
print ('total paid:',totalins)
print ('change:',change)

