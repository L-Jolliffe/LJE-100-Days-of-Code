print(r'''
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
 _________|___________| ;`-.o`"=._; ." ` '`."\ ` . "-._ /_______________|_______
|                   | |o ;    `"-.o`"=._``  '` " ,__.--o;   |
|___________________|_| ;     (#) `-.o `"=.`_.--"_o.-; ;___|___________________
____/______/______/___|o;._    "      `".o|o_.--"    ;o;____/______/______/____
/______/______/______/_"=._o--._        ; | ;        ; ;/______/______/______/_
____/______/______/______/__"=._o--._   ;o|o;     _._;o;____/______/______/____
/______/______/______/______/____"=._o._; | ;_.--"o.--"_/______/______/______/_
____/______/______/______/______/_____"=.o|o_.--""___/______/______/______/____
/______/______/______/______/______/______/______/______/______/______/_____ /
*******************************************************************************
''')
print("Welcome to Jolliffe's Treasure Island.")
print("Your mission is to find the treasure.")

# The \ in the code below tells the code that the ' in You're is text and to not use it to close the code
direction = input('You\'re at a crossroad, where do you want to go? Type "left" or "right".\n').lower()
if direction == "left":
    # Continues to river
    river = input("You come across a river. Do you swim across or wait?\n").lower()
    if river == "wait":
        # Continues to the house
        door_colour = input("You come to a house which has three coloured doors, Red, Blue and Yellow.  What colour door do you go through?\n").lower()
        if door_colour == "red":
            print("You are locked inside a room on fire. Game over.")
        elif door_colour == "blue":
            print("You fall into a trap door flowing into the river. It washes you away into the ocean. Game over.")
        elif door_colour == "yellow":
            print("You find a room full of treasure. Congratulations, you win!")
        else:
            print("You are struck down by lightning. Game over.")

    else:
        print("You are eaten by a crocodile. Game over.")
else:
    print("A tree falls on you. Game over.")