import random

input("Baseball Game v1.0\n\nPress Enter Key to Start...")

alpha = random.randrange(0,9)
beta = random.randrange(0,9)
while beta == alpha:
    beta = random.randrange(0,9)
gamma = random.randrange(0,9)
while gamma == alpha or gamma == beta:
    gamma = random.randrange(0,9)

strike = 0
ball = 0
attempt = 0

gameRunning = True

while gameRunning == True:
    
    requireWriteAgain = False
    question = input("\nEnter 3 single-digit numbers (a,b,c) > ")
    a = int(question[1])
    b = int(question[3])
    c = int(question[5])
    
    if b == a or c == b or c == a:
        print("\nInvalid Number!\n")
        requireWriteAgain = True
        strike = 0
        ball = 0

    if a in [ alpha, beta, gamma ]:
        
        if a == alpha:  
            strike = strike + 1
        else:
            ball = ball +1    
    
    if b in [ alpha, beta, gamma ]:
        
       if b == beta:  
            strike = strike + 1
       else:
            ball = ball +1    
            
    if c in [ alpha, beta, gamma ]:
        
        if c == gamma:  
            strike = strike + 1
        else:
            ball = ball +1    
    
    if strike == 3:
        print("\nYou Won! Congrats\n\nYou tried %d times" % attempt)
        gameRunning = False
       

    elif ( strike > 0 or ball > 0 ) and requireWriteAgain == False:
        print("\n| %d Strikes | %d Balls |" % (strike, ball))
        attempt = attempt + 1
        strike = 0
        ball = 0
        
    elif ( strike == 0 and ball == 0 ) and requireWriteAgain == False:
        print("\nYou Stupid!")
        attempt = attempt + 1
        strike = 0
        ball = 0
