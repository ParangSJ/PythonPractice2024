import random

a = random.randrange(1,100)
c = 10
d = 0
success = False

while c > 0 :
    b = int(input("Guess a number(1~100) > "))
    d = d+1
    if a > b:
        c = c-1
        print("%d is lower than this magic number. %d attempts left" % (b,c))
    
    if a < b:
        c = c-1
        print("%d is higher than this magic number. %d attempts left" % (b,c))
    
    if a == b:
        print("Congrats! Magic Number was %d. You tried %d times." % (a,d))
        c = 0
        success = True
    
if c == 0 and success == False:
    print("GAME OVER")