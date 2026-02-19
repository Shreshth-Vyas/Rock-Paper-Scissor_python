'''
Rock,Paper,Scissor game(version2)
making code for rock , paper and scissor{words}
'''

import random #random module
computer=random.choice(["rock","paper","scissor"])
userchoice=input("Enter your choice ::")
print(f"computer Choice:{computer}")
print(f"User Choice:{userchoice}")
user=userchoice.lower() # converting user choice to lowercase
#the maim game loop
if(computer==user):
    print("draw")
else:
    if(computer== "rock"and user=="paper"):
        print("You win")
    elif(computer=="rock" and user=="scissor"):
        print("Computer Win")
    elif(computer=="paper" and user=="rock"):
        print("Computer Win")
    elif(computer=="paper" and user=="scissor"):
        print("You win")
    elif(computer=="scissor" and user=="paper"):
        print("Computer Win")
    elif(computer=="scissor" and user=="rock"):
        print("You win")
    else:
        print("something is wrong")