import sys

print('''  
*******************************************************************************
          |                   |                  |                     |
 _________|________________.=""_;=.______________|_____________________|_______
|                   |  ,-"_,=""     `"=.|                  |
|___________________|__"=._o`"-._        `"=.______________|___________________
          |                `"=._o`"=._      _`"=._                     |
 _________|_____________________:=._o "=._."_.-="'"=.__________________|_______
|                   |    __.--" , ; `"=._o." ,-"""-._ ".   |
|___________________|_._"  ,. .` ` `` ,  `"-._"-._   ". '__|___________________
          |           |o`"=._` , "` `; .". ,  "-._"-._; ;              |
 _________|___________| ;`-.o`"=._; ." ` '`."\` . "-._ /_______________|_______
|                   | |o;    `"-.o`"=._``  '` " ,__.--o;   |
|___________________|_| ;     (#) `-.o `"=.`_.--"_o.-; ;___|___________________
____/______/______/___|o;._    "      `".o|o_.--"    ;o;____/______/______/____
/______/______/______/_"=._o--._        ; | ;        ; ;/______/______/______/_
____/______/______/______/__"=._o--._   ;o|o;     _._;o;____/______/______/____
/______/______/______/______/____"=._o._; | ;_.--"o.--"_/______/______/______/_
____/______/______/______/______/_____"=.o|o_.--""___/______/______/______/____
/______/______/______/______/______/______/______/______/______/______/[TomekK]
*******************************************************************************-'    o |'||
''')



print("welcome to the Treasure Island")
print("Your mission is to find the treasure")

choice1 = input("Select the direction left or right:\n")

choice1 = choice1.lower()

if choice1 == "left":
    print("Your is choice is left")
    print("Your are going in the direction of Left side")

else:
    print("Your is choice is right")
    print("your fell into a hole")
    print("Game Over")
    sys.exit()

print("You now arrived near the lake")

choice2 = input("choose the action you want to take swim or wait for the boat:\n")

choice2 = choice2.lower()

if choice2 == "wait":
    print("Your choice is waiting for the boat")
    print ("The Boat has come")

else:
    print("your choice is to swim")
    print("Crocodile hunted you down")
    print("Game Over")
    sys.exit()

print("You arrived to the land across the lake")
print("You are now facing a house which has three door")

choice3 = input("Choose the one between these three door Yellow or Red or Blue:\n")

choice3 = choice3.lower()

if choice3 == "yellow":
    print("Your is choice is yellow")
    print("You won the treasure")

elif choice3 == "red":
    print("Your is choice is Red")
    print("you stuck in the trap")
    print("Game Over")
    sys.exit()

else:
    print("Your is choice is Blue")
    print("you chose the door Blue")
    print("Game Over")
    sys.exit()




