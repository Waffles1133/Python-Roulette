
import time
import random
money = 1000


start = input("Press enter to start")

#Idk what happens here
def spin():
    
    global money
    red = False
    black = False
    green = False
    greenTable = False
    tableValue = random.randint(0, 30)

    print("\nyour money:",money)
    
    if money <= 0:
        end = input("You're broke press enter to end")
        if end == "":
            quit()
    
    
    playerChoice = int(input("Your bet?: "))
    
    
    if playerChoice > money:
        print("You dont have that much")
        time.sleep(1.5)
        return spin()
        
    
    money -= playerChoice
    playerColor = input("red, black or green: ").lower()

    print("spinning the table")
    time.sleep(1)
    print("3")
    time.sleep(1)
    print("2")
    time.sleep(1)
    print("1")
    time.sleep(1)

    if playerColor == "red":
        red = True
    
    if playerColor == "black":
        black = True
    
    if playerColor == "green":
        green = True
    
    if tableValue == 30:
        greenTable = True
       
    if tableValue % 2 == 0 and greenTable == False:
        print("It's red")
    
    if tableValue % 2 > 0:
        print("It's black")
       
    if greenTable == True:
        print("It's green")

    if tableValue % 2 == 0 and red == True and greenTable == False:
        money += (playerChoice) * 2
        print("You won",(playerChoice) * 2)
        print("your money:",money)
    
    if tableValue % 2 != 0 and black == True:
        money += (playerChoice) * 2   
        print("You won",(playerChoice) * 2) 
        print("your money:",money)
       
    if tableValue == 30 and green == True:
        money += (playerChoice) * 10
        print("You won",(playerChoice) * 10)
        print("your money:",money)
    
    print(tableValue)

    continu = input("Press enter to continue")
    if continu == "":
        return spin()
    
if start == "":
    spin()