def hello():
    print ('Welcome to the art store')
hello()
itemprice = float(input('Enter the price of one art supply :'))
itemnum = int(input('Enter the amount of supplies bought :'))
def totalp(price, number):
    total = price * number
    return total
totalcost = totalp(itemprice, itemnum)
roundedtot =  round(totalcost, 2)
print ('total:',roundedtot)
paid = float(input('how much did the customer give :'))
if paid < roundedtot:
    print ('they didnt pay enough')
    paid = float(input('how much did the customer give :'))
def calcchange(total, paid):
    change = paid - total
    return change
changedue = calcchange(roundedtot, paid)
roundchange = round(changedue,2)
print ('heres your change:',roundchange)
def ty (items):
    if items > 9:
        return 'wow you bought a lot'
    else:
        return 'thank you for shopping here'
print('=====================')
print('supply(',itemnum,')    $',itemprice)
print('total: $',roundedtot)
tax = roundedtot * 0.065
taxedtot = roundedtot + tax
taxedtot = round (taxedtot,2)
print('taxed total: $',taxedtot)
mess = ty(itemnum)
print(mess)
print('=====================')