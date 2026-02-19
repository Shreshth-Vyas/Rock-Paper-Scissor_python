'''
Rock,Paper,Scissor game(version3)
making the computer speak(the fun part)
'''

import pyttsx3 # library for text to speak
import random # random module
engine = pyttsx3.init() # initialize
def fun(text): # function for speaking and printing the result
    print(text)
    engine.say(text)
    engine.runAndWait()
computer=random.choice(["rock","paper","scissor"])
userchoice=input("Enter your choice ::")
print(f"computer Choice:{computer}")
print(f"User Choice:{userchoice}")
user=userchoice.lower() # converting user choice to lowercase
# the main game procedure
if(computer==user):
    fun(" Great minds think alike! It's a tie")
else:
    if(computer== "rock"and user=="paper"):
        fun("Oh no !!!! . You wrapped me up!!!!. You. win")
    elif(computer=="rock" and user=="scissor"):
        fun("BOOM !! BOOM!!. My rock crushes your scissor.I. win")
    elif(computer=="paper" and user=="rock"):
        fun("I wrapped it up!!. Better .luck next time")
    elif(computer=="paper" and user=="scissor"):
        fun("Snip!! Snip!! your scissor cut my defences down!!. You. win")
    elif(computer=="scissor" and user=="paper"):
        fun("Slice and dies !!! .I. win")
    elif(computer=="scissor" and user=="rock"):
        fun("ouch!! ouch!!. your rock. smashed my scissors. You, win")
    else:
        fun("There a mistake!!Try again")