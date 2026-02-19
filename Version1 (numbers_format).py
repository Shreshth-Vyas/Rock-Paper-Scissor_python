'''
Rock,Paper,Scissor game(version1)
1-rock
2-paper
3-scissor
'''

# The number based game-------------- 

import random # for computer to make random choice
userdict={1:"rock",2:"paper",3:"scissor"}
# computerdict={"rock":1,"paper":2,"scissor":3}
computer=random.choice([1,2,3]) # options for computer to choose 
# print(f"DEBUG: The computer secrectly picked: {computer}") ----------||to debug what computer choose||
userchoice=int(input("Enter your userchoice ::"))
player=userdict[userchoice] #storing choice of user
print(f"Computer Choice:{userdict[computer]}") # printing computer choice
print(f"User userchoice:{userdict[userchoice]}")# printing user choice 
# logic of game in the terms of 1,2,3
if(computer==userchoice):
    print("draw")
else:
    if(computer==1 and userchoice==2):
        print("You win")
    elif(computer==1 and userchoice==3):
        print("Computer Win")
    elif(computer==2 and userchoice==1):
        print("Computer Win")
    elif(computer==2 and userchoice==3):
        print("You win")
    elif(computer==3 and userchoice==2):
        print("Computer Win")
    elif(computer==3 and userchoice==1):
        print("You win")
    else:
        print("something is wrong")


