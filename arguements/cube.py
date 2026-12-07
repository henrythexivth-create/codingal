def cubed(number):
    return number * number * number
def three(number):
    if number % 3 == 0:
        return cubed(number)
    else:
        return False
n = int(input('enter a number to chenck if it is divisible by 3 :'))
print(three(n))