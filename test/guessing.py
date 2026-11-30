lives = 5
number = 9
while lives >= 1:
    guess = int(input('enter your guess: '))
    
    if guess == (9):
        print('correct')
        lives = 0
    elif guess in range (8,11):
        print ('HOT')
        lives -= 1
    elif guess in range (6, 13):
        print ('warm')
        lives -= 1
    elif guess in range (4,15):
        print ('cold')
        lives -= 1
    else:
        print ('freezing')
        lives -= 1
    for i in range (lives):
        print ('* ',end='')
print ('the number was 9')

